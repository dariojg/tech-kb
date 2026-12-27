# Skill: ficha de problema

## Escenario
Alguien llega con "quiero automatizar mi trabajo". Antes de construir nada hay que convertir eso en un problema concreto: qué duele, a quién, cómo se resuelve hoy y cómo se sabría que mejoró. Esta skill guía ese trabajo y **verifica con un script** que la ficha quede completa.

## Estructura
```text
ficha-de-problema/
├── SKILL.md                  pasos y reglas
├── references/formato.md     el formato de la ficha
└── scripts/revisar.py        comprueba que estén las 4 secciones, con contenido
```
Junto a la carpeta de la skill hay dos fichas de prueba: `ficha-ejemplo.md` (completa) y `ficha-incompleta.md`.

## Cómo funciona por dentro
1. **Descubrimiento:** el agente solo ve el nombre y la descripción.
2. **Activación:** si la persona dice "ayudame a definir mi problema", la descripción coincide y se carga `SKILL.md`.
3. **Ejecución:** el agente hace las cuatro preguntas, redacta la ficha según `references/formato.md` (que lee recién ahí) y corre `scripts/revisar.py`.

## Verificarla con el validador oficial
```bash
uv pip install skills-ref
agentskills validate ficha-de-problema
```
Salida: `Valid skill: ficha-de-problema`.

## Probar el script solo
```bash
python3 ficha-de-problema/scripts/revisar.py ficha-ejemplo.md      # ficha completa
python3 ficha-de-problema/scripts/revisar.py ficha-incompleta.md
```
La primera imprime `ficha completa`. La segunda:
```text
la seccion 'A quien' esta vacia
falta la seccion 'Como se resuelve hoy'
falta la seccion 'Como sabria que mejoro'
```
y termina con código de salida 1, que es lo que el agente interpreta como "corregí".

## Instalarla
```bash
cp -r ficha-de-problema ~/.claude/skills/        # Claude Code (personal)
cp -r ficha-de-problema .opencode/skills/        # opencode (proyecto)
```
Después, en el agente: "Ayudame a definir mi problema".

## Variaciones
- Hacé que el script verifique también que "Cómo sabría que mejoró" contenga un número.
- Agregá `assets/plantilla.md` y mencionala en `SKILL.md`.
- Escribí una segunda skill, `matriz-de-decision`, y comprobá que no se activen entre sí.
