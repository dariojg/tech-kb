# Referencia de Obsidian

## Sintaxis
| Elemento | Sintaxis |
|---|---|
| Enlace | `[[Nota]]`, `[[Carpeta/Nota]]`, `[[Nota\|texto]]` |
| A encabezado | `[[Nota#Encabezado]]` |
| A bloque | `[[Nota#^id-de-bloque]]` (el bloque lleva `^id-de-bloque` al final) |
| Incrustar | `![[Nota]]`, `![[Imagen.png\|100]]`, `![[Nota#^id]]` |
| Enlace Markdown | `[texto](Nota%20con%20espacios)` |
| Etiqueta | `#etiqueta`, anidada `#grupo/sub` |
| Propiedades | bloque YAML entre `---` al inicio del archivo |

(Dentro de una tabla de Markdown, la barra vertical del alias se escapa con `\`.)

## Propiedades por defecto
`tags`, `cssclasses`, `aliases`.

## Tipos de propiedad
Texto, lista, número, casilla, fecha, fecha y hora, etiquetas.

## Estructura de una bóveda
```text
mi-boveda/
├── .obsidian/        configuración (ignorar workspace.json en Git)
├── nota.md
└── carpeta/otra-nota.md
```
Configuración global: `~/.config/obsidian/` (Linux).

## Complementos del núcleo útiles
Backlinks, Tags view, Properties view, Note composer, Bases.

## Etiquetas válidas
Letras, números, guion bajo, guion y barra; al menos un carácter no numérico.
