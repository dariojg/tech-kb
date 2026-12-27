# Permisos de proyecto: qué corre solo, qué pregunta y qué nunca pasa

## El escenario
Trabajás en un proyecto Node con Claude Code. Cada vez que quiere correr los tests te pregunta "¿permitís `npm run test`?". Después de la décima vez aprobás sin leer, que es justo lo que los permisos intentan evitar. Querés lo contrario:

- Lo **seguro y repetitivo** (tests, lint) corre sin preguntar.
- Lo **riesgoso pero a veces válido** (limpiar archivos con git) te pregunta.
- Lo **que nunca debe pasar** (leer secretos, hacer push) queda bloqueado.

## La configuración
Guardala en `.claude/settings.json` (compartida con el equipo, va a git) o en `.claude/settings.local.json` (solo tuya, fuera de git):

```json
{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "permissions": {
    "allow": ["Bash(npm run lint)", "Bash(npm run test *)"],
    "ask":   ["Bash(git clean *)"],
    "deny":  ["Read(./.env)", "Read(./.env.*)", "Bash(git push *)"]
  }
}
```

## Cómo se lee cada línea
Las reglas tienen el formato `Herramienta(patrón)`. El `*` es un comodín.

| Regla | En criollo |
|---|---|
| `Bash(npm run lint)` | correr exactamente `npm run lint` |
| `Bash(npm run test *)` | `npm run test` más lo que sea: `npm run test unit`, `npm run test --watch` |
| `Bash(git clean *)` | cualquier `git clean …` |
| `Read(./.env)` | leer el archivo `.env` de este proyecto |
| `Bash(git push *)` | cualquier `git push …` |

## Qué pasa cuando Claude intenta cada cosa
| Claude pide… | Resultado | Por qué |
|---|---|---|
| `npm run lint` | corre sin preguntar | está en `allow` |
| `npm run test unit` | corre sin preguntar | coincide con `npm run test *` |
| `npm install lodash` | **te pregunta** | no coincide con ninguna regla: aplica el modo normal |
| `git clean -fd` | **te pregunta** | está en `ask` |
| leer `.env` | **bloqueado** | está en `deny` |
| `git push origin main` | **bloqueado** | está en `deny` |

## La regla de oro: el orden de evaluación
Claude Code revisa **primero `deny`, después `ask`, después `allow`**, y gana la **primera coincidencia**. Consecuencias:

- Un `deny` amplio **pisa** a un `allow` específico. Si tuvieras `"deny": ["Bash(git *)"]` y `"allow": ["Bash(git status)"]`, `git status` quedaría bloqueado.
- Lo que no coincide con nada cae en el comportamiento del modo de permisos (normalmente: preguntar).

## Los detalles que más confunden
**El espacio antes del `*` importa:**
```text
Bash(ls *)   → coincide con "ls", "ls -la"      pero NO con "lsof"
Bash(ls*)    → coincide con todas las anteriores Y con "lsof"
```

**Herramientas de MCP:**
```json
"allow": ["mcp__github__create_issue", "mcp__figma__*"]
```
`mcp__<servidor>__<herramienta>`; con `*` permitís todas las de un servidor.

**Rutas:** `./.env` es relativo al proyecto. Hay formas para absolutas y para el directorio home (ver la referencia de *Claude Code*).

## Dónde va cada archivo
| Archivo | Quién lo ve | ¿Va a git? |
|---|---|---|
| `~/.claude/settings.json` | solo vos, en todos tus proyectos | no |
| `.claude/settings.json` | todo el equipo | **sí** |
| `.claude/settings.local.json` | solo vos, en este proyecto | no |

Las **listas se combinan** entre archivos: las reglas `allow` del proyecto y las tuyas se suman. Si el mismo valor simple (como `model`) aparece en dos lados, gana el de mayor prioridad.

## Cómo comprobar que se aplicó
Dentro de Claude Code, el comando `/permissions` muestra las reglas vigentes. `/status` muestra de qué archivos de configuración se están leyendo. Si una regla "no anda", casi siempre es: el archivo está en la ruta equivocada, el JSON tiene una coma de más (el formato es estricto, sin comentarios), o un `deny` anterior la pisa.

## Límites
Las reglas sobre `Bash` trabajan sobre el **texto** del comando, así que `Bash(curl *)` no frena `/usr/bin/curl` ni `sh -c 'curl …'`. Son una ayuda para no aprobar a ciegas, **no un límite de seguridad**. Para garantías, sumá un hook (ver el ejemplo «hook-bloquear-rm» de *Claude Code*) y aislamiento.

Un detalle más: `.claudeignore` **no existe** para Claude Code. Para ocultar archivos se usan reglas `deny` sobre `Read`, como arriba.

## Qué aprendiste con este ejemplo
Los permisos son **tres listas ordenadas** (deny → ask → allow). Se piensan por *riesgo*, no por herramienta: lo repetitivo y seguro se automatiza, lo dudoso pregunta, lo peligroso se bloquea.

Basado en: [Settings](https://code.claude.com/docs/en/settings) y [Permissions](https://code.claude.com/docs/en/permissions). Concepto completo en los conceptos de *Claude Code*, sección 5.

## Ver también
- [La referencia de Claude Code](../../referencia.md)
- [El ejemplo «hook-bloquear-rm» de Claude Code](../hook-bloquear-rm/README.md)
- [Los conceptos de Claude Code](../../conceptos.md)
