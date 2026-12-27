# Problemas conocidos de GitHub

## `Permission denied (publickey)`
GitHub no tiene tu clave pública, o el cliente usa otra clave. Verificá con `ssh -T git@github.com`.

## El token no funciona por SSH
Los tokens de granularidad fina son solo para HTTPS.

## Subí un secreto
Revocalo y generá otro: borrarlo del archivo no lo saca del historial.

## `rejected ... non-fast-forward`
El remoto tiene commits que no tenés. `git pull` y volvé a empujar.

## Conflictos al integrar
Dos ramas editaron las mismas líneas. Resolvé los marcadores y commiteá.

## La acción no corre
El archivo no está en `.github/workflows/`, o el disparador no coincide con tu rama.

## Un agente hizo cambios en `main`
Trabajá con ramas y pull requests; revisá antes de integrar.
