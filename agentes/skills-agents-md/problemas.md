# Problemas conocidos de skills y AGENTS.md

## La skill no se activa
Casi siempre es la descripción. Tiene que decir **cuándo** usarla, con las palabras que usaría la persona.

## `Directory name '...' must match skill name '...'`
La carpeta y el campo `name` deben coincidir.

## El comando `skills-ref` no existe
Después de `pip install skills-ref`, el ejecutable es `agentskills`.

## Dos archivos que se pisan
Con `CLAUDE.md` y `AGENTS.md` en la misma carpeta, Claude Code lee el primero. Para unificar, importá con `@AGENTS.md`.

## Enlace simbólico entre CLAUDE.md y AGENTS.md
Las herramientas de edición de Claude Code se niegan a escribir a través de un enlace simbólico, y en Windows el clon puede traer un archivo de texto en lugar del enlace.

## Campos propios de cada herramienta
Los campos que agrega una herramienta al encabezado (en Claude Code, por ejemplo, los de invocación manual) no son del estándar y otra herramienta los ignora.

## Scripts con efectos
Una skill puede ejecutar código con tus permisos. Leé los `scripts/` antes de instalar una skill ajena.
