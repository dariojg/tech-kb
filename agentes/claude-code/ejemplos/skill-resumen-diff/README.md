# Skill `resumen-diff`: del diff al resumen y al mensaje de commit, con un comando

## El escenario
Pasaste la tarde trabajando con Claude. Tocaste seis archivos y ahora tenés que escribir el mensaje de commit y la descripción del PR. Sin automatizar, el ritual es siempre el mismo:

1. Correr `git diff` en la terminal.
2. Copiar la salida.
3. Pegarla en la conversación con "resumime esto y proponé un mensaje de commit".
4. Repetirlo mañana, y pasado.

Es un procedimiento **que repetís igual cada vez**. Esa es la señal de que va en una skill.

## Qué hace la skill
Escribís `/resumen-diff` y Claude recibe el diff ya pegado, junto con las instrucciones de cómo resumirlo. No copiás nada.

## Cómo funciona por dentro
El archivo `SKILL.md` tiene tres partes:

```markdown
---
name: resumen-diff
description: Resume en lenguaje simple los cambios sin commitear del repositorio. Usar cuando se pida un resumen de cambios o un mensaje de commit.
disable-model-invocation: true
---

Estos son los cambios actuales:

!`git diff HEAD`

Resumilos en 5 líneas como máximo, agrupados por tema, y proponé un mensaje de commit.
```

- **El frontmatter** (entre los `---`) configura la skill. `name` es el comando (`/resumen-diff`); `description` es lo que Claude lee para saber de qué trata.
- **La línea `` !`git diff HEAD` ``** es el truco. Claude Code ejecuta ese comando **antes** de enviarle nada al modelo y reemplaza la línea por lo que el comando imprimió. El modelo nunca ve el comando: ve el diff.
- **`disable-model-invocation: true`** significa "solo si yo la invoco". Sin esa línea, Claude podría decidir por su cuenta cargar la skill cada vez que hablás de cambios. Para una acción que querés controlar, conviene dejarla en manual.

Qué recibe el modelo cuando escribís `/resumen-diff` (simplificado):

```text
Estos son los cambios actuales:

diff --git a/src/login.ts b/src/login.ts
@@ -12,7 +12,9 @@
-  if (user.password === input) {
+  if (await verify(user.passwordHash, input)) {
...

Resumilos en 5 líneas como máximo, agrupados por tema, y proponé un mensaje de commit.
```

## Instalación
```bash
# personal (disponible en todos tus proyectos)
mkdir -p ~/.claude/skills && cp -r skill-resumen-diff ~/.claude/skills/resumen-diff

# o solo para un proyecto
mkdir -p .claude/skills && cp -r skill-resumen-diff .claude/skills/resumen-diff
```
La carpeta se tiene que llamar igual que el `name` del frontmatter.

## Uso paso a paso
1. Hacé cambios en un repositorio git.
2. Abrí Claude Code en esa carpeta y escribí `/resumen-diff`.
3. Claude responde con algo de este estilo:

```text
Resumen
- Autenticación: el login ahora compara contra un hash en vez de la contraseña en texto plano.
- Tests: se agregó un caso para contraseña incorrecta.
- Docs: se actualizó el README con el nuevo flujo.

Mensaje de commit propuesto:
  Verificar contraseña con hash en el login
```

## Variaciones útiles
**Solo lo que ya está en staging:**
```markdown
!`git diff --staged`
```

**Que el diff largo no ensucie tu conversación.** Con `context: fork` la skill corre en una ventana aparte y te devuelve solo el resultado:
```markdown
---
name: resumen-diff
description: Resume los cambios sin commitear.
disable-model-invocation: true
context: fork
---
```

**Si el diff es enorme**, empezá con un panorama antes de pedir el detalle:
```markdown
!`git diff HEAD --stat`
```

## Cuándo falla
- **No estás en un repositorio git:** el comando devuelve error y ese error es lo que llega al modelo.
- **No hay cambios:** el diff queda vacío y Claude te lo dice.
- **El diff es muy grande:** ocupa contexto. Usá `--stat` o un diff por carpeta.

## Qué aprendiste con este ejemplo
Una skill es **un procedimiento guardado**. Se carga solo cuando lo necesitás, puede traer **datos frescos** del sistema con `` !`comando` ``, y `disable-model-invocation` decide si la dispara Claude o la disparás vos.

Basado en: [Skills](https://code.claude.com/docs/en/skills). Concepto completo en los conceptos de *Claude Code*, sección 7.

## Ver también
- [Los conceptos de Claude Code](../../conceptos.md)
