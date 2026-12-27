# Problemas conocidos de Obsidian

## Enlaces rotos tras renombrar desde fuera
Renombrar en la terminal no actualiza los enlaces. Hacelo desde Obsidian, o revisá con un script como el del ejemplo.

## Dos notas con el mismo nombre
Obliga a escribir la ruta en el enlace.

## Caracteres que rompen enlaces
`# | ^ : %% [[ ]]` en un nombre de archivo.

## Bóveda dentro de otra bóveda
Los enlaces son locales y no se actualizan bien.

## `workspace.json` ensucia el historial de Git
Agregá `.obsidian/workspace.json` y `.obsidian/workspaces.json` a `.gitignore`.

## Un archivo que no es Markdown no se enlaza
Hay que escribir la extensión: `[[Figura 1.png]]`.

## La caché de metadatos se desincroniza
Se puede reconstruir desde los ajustes, en la sección de archivos y enlaces.

## Bóveda en la carpeta del sistema de Obsidian
No la crees ahí: puede corromper datos.

## Complementos de la comunidad
Son código de terceros con acceso a tus notas.

## Un agente que escribe sin convención
Si no le explicás el formato (propiedades, etiquetas, carpetas), genera notas inconsistentes. Documentalo en un `AGENTS.md`.
