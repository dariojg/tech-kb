# Analizar una bóveda sin abrir Obsidian

## Escenario
Tenés notas de un estudio de diseño: clientes, proyectos y criterios. Querés saber qué está conectado con qué, qué enlaces se rompieron y en qué estado está cada proyecto, sin abrir la aplicación. Es lo mismo que haría un agente para "conocer" tu base de conocimiento.

## Archivos
- `boveda-de-ejemplo/`: 8 notas con enlaces, propiedades y etiquetas.
- `analizar_boveda.py`: lee los archivos y calcula enlaces, retroenlaces, enlaces rotos y propiedades.

## La bóveda
```text
boveda-de-ejemplo/
├── Inicio.md
├── Clientes.md
├── Proyectos.md
├── Criterios de diseño.md
├── clientes/    Panadería Luna.md, Estudio Norte.md
└── proyectos/   Identidad Luna.md, Sitio Norte.md
```
Se puede abrir como bóveda en Obsidian (Abrir carpeta como bóveda). Los proyectos tienen propiedades `cliente` (con un enlace), `estado` y `tags`.

## Correrlo
```bash
python3 analizar_boveda.py
```
Salida:
```text
8 notas

Retroenlaces (quien apunta a cada nota):
  Clientes                     <- ['Inicio']
  Criterios de diseño          <- ['Inicio', 'proyectos/Identidad Luna', 'proyectos/Sitio Norte']
  Inicio                       <- []
  Proyectos                    <- ['Inicio']
  clientes/Estudio Norte       <- ['Clientes', 'proyectos/Sitio Norte']
  clientes/Panadería Luna      <- ['Clientes', 'proyectos/Identidad Luna']
  proyectos/Identidad Luna     <- ['Criterios de diseño', 'Proyectos', 'clientes/Panadería Luna']
  proyectos/Sitio Norte        <- ['Proyectos', 'clientes/Estudio Norte']

Enlaces rotos: [('proyectos/Sitio Norte', 'Presupuesto 2027')]

Notas sin ningun enlace entrante: ['Inicio']

Proyectos y su estado:
  Proyectos: estado=None cliente=None
  proyectos/Identidad Luna: estado=en curso cliente="[[clientes/Panadería Luna]]"
  proyectos/Sitio Norte: estado=pendiente cliente="[[clientes/Estudio Norte]]"
```

## Qué mirar
1. **Retroenlaces:** `Criterios de diseño` es citado por tres notas: es un nodo central. Las propiedades también cuentan como enlaces (la propiedad `cliente`).
2. **Enlace roto:** `[[Presupuesto 2027]]` en `Sitio Norte` apunta a una nota que no existe. En Obsidian se vería como un enlace pendiente.
3. **Nota sin entrantes:** `Inicio` es la raíz, es esperable. Una nota aislada que no debería serlo es una señal.
4. **Un detalle del script:** la fila `Proyectos: estado=None` aparece porque el filtro busca la palabra "proyecto" dentro de las etiquetas y `Proyectos.md` tiene la etiqueta `proyectos`. Es un falso positivo del filtro, no de la bóveda: un buen ejercicio de práctica.
5. **Resolución de enlaces:** `[[Criterios de diseño]]` se resuelve sin ruta porque su nombre es único; si hubiera dos notas con ese nombre, el script no lo resuelve (Obsidian pediría la ruta).

## Variaciones
- Corregí el filtro para que `Proyectos.md` no cuente como proyecto.
- Agregá detección de notas sin propiedades.
- Hacé que el script liste las tareas pendientes (`- [ ]`) de toda la bóveda.
- Pedile a un agente (`agentes/claude-code/` u `opencode`) que haga este análisis leyendo los archivos y compará.
