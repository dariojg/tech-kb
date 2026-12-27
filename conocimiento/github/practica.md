# Práctica de GitHub

## Ejercicios
**1.** Corré `flujo.sh` y explicá cada bloque de la salida.
**2.** Creá una cuenta, un repositorio vacío y subí una carpeta tuya.
**3.** Configurá SSH con tu clave y verificá con `ssh -T git@github.com`.
**4.** Creá un token de granularidad fina limitado a un repositorio y usalo por HTTPS. Probá usarlo por SSH: ¿qué pasa?
<details><summary>Pista</summary>Los tokens de granularidad fina no funcionan por SSH.</details>
**5.** Subí a propósito un archivo con un falso secreto, borralo en otro commit y buscá en el historial (`git log -p`). Sacá la conclusión.
**6.** Agregá un `.gitignore` y comprobá que `git status` ya no ve esos archivos.
**7.** Abrí un pull request entre dos ramas y dejá un comentario.
**8.** Copiá `ci.yml` a `.github/workflows/` en un repositorio con un `probar.py` y mirá la pestaña Actions.
**9.** Pedile a un agente que corrija algo en una rama y revisá el cambio antes de integrarlo.

## Proyecto integrador
Un repositorio con tu sistema (flujos exportados, skills, configuración sin secretos), una prueba automática en Actions y una regla propia de que todo cambio de un agente entra por pull request.

## Autoevaluación
- ¿Qué diferencia hay entre Git y GitHub?
- ¿Por qué borrar un secreto no alcanza?
- ¿Cuándo sirve un token y cuándo SSH?
- ¿Qué hace `actions/checkout`?
- ¿Por qué un pull request es una buena forma de aprobación humana?
