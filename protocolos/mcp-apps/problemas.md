# Problemas conocidos de MCP Apps

## La interfaz no aparece
El cliente puede no soportar la extensión. El soporte varía; la herramienta igual funciona y devuelve texto.

## Pantalla en blanco
Revisá `csp`: sin dominios declarados, el iframe bloquea casi toda conexión externa.

## La interfaz no puede llamar a una herramienta
La herramienta debe tener `"app"` en `visibility`.

## Dos formatos de `_meta`
Ves `ui.resourceUri` y `ui/resourceUri`. El segundo es el formato antiguo, deprecado; el SDK emite ambos.

## Servidores stdio
Igual que en cualquier servidor stdio: nada de `console.log`.

## HTML con dependencias externas
Un `<script src="https://cdn...">` falla si no declarás el dominio. Para algo simple, incluí todo en un único HTML.
