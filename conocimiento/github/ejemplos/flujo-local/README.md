# Flujo de Git con un remoto local

## Escenario
Querés entender el ciclo clonar → rama → commit → push → integrar sin depender de una cuenta. El script usa un repositorio "bare" en una carpeta temporal como si fuera GitHub.

## Archivos
- `flujo.sh`: ejecuta el ciclo completo y limpia al final.
- `ci.yml`: un flujo de GitHub Actions de ejemplo (ejecuta `python3 probar.py` en cada push a `main` y en cada pull request).

## Correrlo
```bash
./flujo.sh
```
Salida:
```text
== rama de trabajo
== ramas en el remoto
refs/heads/cambio-titulo
refs/heads/main
== integrar (lo que hace el boton Merge de un pull request)
== historial
*   e15b8ba Integra cambio-titulo
|\
| * 1b9812c Agrega descripcion
|/
* 533a57c Primer commit
== otra persona clona y ve lo mismo
# Proyecto
Descripcion del proyecto
```
(Los identificadores de commit varían en cada corrida.)

## Qué mirar
1. El gráfico muestra la rama que se separa y se vuelve a unir.
2. `git ls-remote --heads` muestra qué ramas existen en el remoto.
3. La segunda persona recibe `main` ya integrada.

## Con GitHub de verdad
Cambiá el remoto por `git@github.com:usuario/repo.git`. En vez del merge local, abrís un pull request y alguien lo revisa. Para `ci.yml`, copialo a `.github/workflows/ci.yml` de un repositorio que tenga un `probar.py`.

## Variaciones
- Provocá un conflicto editando la misma línea en dos ramas y resolvelo.
- Pedile a un agente que haga un cambio en una rama y revisá el diff antes de integrar.
