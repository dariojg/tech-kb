# Conceptos de Obsidian

## 1. El problema que resuelve
Venís juntando conocimiento de tu práctica: notas de clientes, decisiones de diseño, referencias, ideas. Está en archivos sueltos, mails y la memoria. Cuando necesitás algo, no lo encontrás, y no ves qué se relaciona con qué. Un agente al que quieras dar ese conocimiento tampoco puede usarlo. Obsidian resuelve las dos cosas con una idea simple: **notas en archivos de texto, conectadas entre sí con enlaces**.

## 2. Cómo funciona por dentro
```text
mi-boveda/                      ← una carpeta común del sistema de archivos
├── Inicio.md                   ← cada nota es un archivo Markdown
├── clientes/Panadería Luna.md
└── proyectos/Identidad Luna.md
        contiene:  "Cliente: [[clientes/Panadería Luna]]"   ← el enlace es solo texto
```
No hay base de datos oculta: **la red de notas es el texto de los archivos**. Obsidian lee los `[[enlaces]]` de todas las notas, calcula quién apunta a quién (los *retroenlaces*) y lo muestra en pantalla y como un gráfico. Un script o un agente puede hacer exactamente lo mismo leyendo los archivos, que es lo que muestra el ejemplo. Para guardar datos tipo ficha (estado, cliente, fecha) se usan **propiedades**: un bloque YAML al inicio de la nota.

## 3. Un recorrido típico
1. Abrís la bóveda de ejemplo como bóveda en Obsidian y navegás por los enlaces.
2. Mirás los retroenlaces de "Criterios de diseño": ves qué proyectos lo citan.
3. Corrés el analizador: calcula los mismos retroenlaces y detecta un enlace roto.
4. Le pedís a un agente que responda "¿qué proyectos están en curso?" leyendo solo los archivos.

## 4. Una bóveda es una carpeta
Según la documentación, Obsidian guarda las notas como **archivos de texto Markdown** en una *bóveda*, que es una carpeta de tu sistema de archivos con sus subcarpetas. Como son archivos comunes:
- se editan con cualquier otro editor (por ejemplo `nvim`);
- se versionan con Git, o se sincronizan con Dropbox, iCloud, OneDrive u otros;
- **un agente los lee y los escribe directamente**, con las mismas herramientas con que lee código.

Obsidian actualiza solo la bóveda cuando algo cambia desde afuera. Se pueden abrir varias carpetas como bóvedas separadas (trabajo y estudio, por ejemplo).

La carpeta `.obsidian` dentro de la bóveda guarda las preferencias (atajos, temas, complementos). Si versionás con Git, la documentación sugiere ignorar `.obsidian/workspace.json` y `.obsidian/workspaces.json`, que cambian cada vez que abrís un archivo. No crees una bóveda dentro de otra: los enlaces son locales a cada bóveda y no se actualizan bien.

## 5. Enlaces internos: lo que vuelve útil la bóveda
Dos formatos equivalentes:
```markdown
[[Panadería Luna]]                                  enlace tipo wiki (por defecto)
[Panadería Luna](Panader%C3%ADa%20Luna)             enlace Markdown (con espacios codificados)
```
- Con carpeta: `[[clientes/Panadería Luna]]` (la ruta parte de la raíz y usa `/`).
- A un encabezado: `[[Identidad Luna#Paleta]]`.
- Texto distinto del enlace: `[[proyectos/Identidad Luna|la identidad]]`.
- A un archivo que no es Markdown hay que escribir la extensión: `[[Figura 1.png]]`.
- Evitá en los nombres los caracteres `# | ^ : %% [[ ]]`.

Si el enlace apunta a una nota que no existe, Obsidian la crea al hacer clic en esa ubicación. Si renombrás un archivo, Obsidian actualiza los enlaces (se puede desactivar).

### Incrustar
Un signo de exclamación incrusta el contenido: `![[Nota]]`, `![[Imagen.png|100]]` (con ancho), `![[Nota#^id-de-bloque]]` (un bloque).

### Retroenlaces
Un **retroenlace** es el enlace inverso: si A enlaza a B, B tiene un retroenlace desde A. El complemento *Backlinks* los muestra. Son lo que convierte una carpeta de notas en una red: desde cualquier nota ves qué otras la mencionan.

## 6. Propiedades: datos estructurados en el encabezado
Un bloque YAML al principio del archivo:
```markdown
---
tags: [proyecto, identidad]
cliente: "[[clientes/Panadería Luna]]"
estado: en curso
---
```
Tipos: texto, lista, número, casilla, fecha, fecha y hora, etiquetas. Una vez que un nombre de propiedad tiene tipo, **todas las propiedades con ese nombre en la bóveda usan el mismo tipo**. Hay tres por defecto: `tags`, `cssclasses` y `aliases`.

Las propiedades convierten notas en **registros consultables**: "todos los proyectos con `estado: en curso`". Un agente puede hacerlo leyendo el encabezado; el complemento Bases lo hace desde la aplicación.

## 7. Alias y etiquetas
**Alias:** nombres alternativos de una nota, siempre como lista:
```markdown
---
aliases:
  - Doggo
  - Woofer
---
```
**Etiquetas:** `#reunion` en el texto, o en la propiedad `tags`. Se anidan con barras: `#bandeja/por-leer`; buscar `tag:bandeja` encuentra también las anidadas. Una etiqueta debe tener al menos un carácter no numérico (`#1984` no es válida; `#y1984` sí).

## 8. Qué conviene hacer con enlaces y qué con propiedades
| Querés expresar | Usá |
|---|---|
| "esta nota se relaciona con aquella" | un enlace |
| "este proyecto es de este cliente" | una propiedad con un enlace (como en el ejemplo) |
| "es un proyecto / un cliente" | una etiqueta |
| "está en curso / pendiente" | una propiedad |

## 9. La bóveda como base de conocimiento de un agente
Es la forma más simple de **dar conocimiento propio** a un agente (ver `fundamentos/rag/`):
- **Sin infraestructura:** el agente lee los archivos con sus herramientas de lectura y búsqueda; para empezar no hace falta una base vectorial.
- **Navegación por enlaces:** el agente sigue los `[[enlaces]]` como un humano, y los retroenlaces le dicen qué más habla de un tema.
- **Escritura:** el agente puede agregar notas y completar propiedades (con la aprobación que decidas).
- **Un `AGENTS.md` en la raíz** de la bóveda le explica la convención (qué significa cada etiqueta, dónde van las notas nuevas): ver `agentes/skills-agents-md/`.

El ejemplo `ejemplos/analizar-boveda/` muestra lo que un script (o un agente) puede extraer de una bóveda sin abrir Obsidian: retroenlaces, enlaces rotos, notas aisladas y estado de los proyectos.

## 10. Obsidian CLI
La ayuda de Obsidian menciona una interfaz de línea de comandos que permite controlar la aplicación desde la terminal (buscar, crear notas, abrir la nota diaria). Requiere una versión reciente y que la aplicación esté en ejecución; consultá la página de ayuda correspondiente para su instalación.

## 11. Complementos y servicios
- **Complementos del núcleo** (vienen incluidos, se activan o no): retroenlaces, vista de etiquetas, vista de propiedades, compositor de notas, entre otros.
- **Complementos de la comunidad:** los instala cada persona; **son código de terceros con acceso a tus notas**: revisá lo que instalás.
- **Sync** y **Publish** son servicios de pago. Para sincronizar gratis, Git funciona porque son archivos de texto.

## 12. Límites
- Los enlaces son por nombre de archivo: dos notas con el mismo nombre en carpetas distintas obligan a escribir la ruta.
- Un agente que escribe puede romper enlaces si renombra archivos fuera de Obsidian: **renombrar desde Obsidian** actualiza los enlaces; renombrar desde la terminal, no.
- Lo que está en la bóveda es lo que el agente puede ver: si hay datos de terceros, pensá antes de dárselo a un modelo en la nube.

## Decisiones y trampas de diseño
- **Enlace o propiedad.** "Esta nota se relaciona con aquella" es un enlace. "Este proyecto es de este cliente" es una propiedad con un enlace. "Está en curso" es una propiedad. Mezclar estas tres cosas en texto libre hace que ni vos ni un agente puedan consultar la bóveda de forma fiable.
- **Convención antes que volumen.** Con 15 notas todo se encuentra; con 500, solo lo que siguió una convención (nombres, etiquetas, propiedades). Decidila temprano y escribila en un `AGENTS.md` en la raíz.
- **Quién renombra.** Renombrar una nota desde Obsidian actualiza los enlaces; desde la terminal, no. Si un agente reorganiza archivos, revisá enlaces rotos después (el analizador del ejemplo los encuentra).
- **Enlaces rotos no son siempre errores.** Un enlace a una nota que todavía no existe es una marca de "falta escribir esto". Lo problemático es que quede por olvido.
- **Datos de terceros.** Una bóveda con información de clientes que le das a un modelo en la nube sale de tu máquina. Decidí qué carpetas puede leer el agente.
- **Complementos de la comunidad.** Son código de terceros con acceso a tus notas. Instalá pocos y de fuentes que conozcas.

## Siguiente paso
`ejemplos/analizar-boveda/`.
