# Práctica de MCP

## Ejercicios
**1. Leer los mensajes.** Corré `ejemplos/dialogo-jsonrpc/`. En una hoja anotá qué campos tiene cada pedido y cada respuesta.
**2. Romper el orden.** Hacé `tools/list` sin `initialize`. ¿Qué error aparece y qué te dice del ciclo de vida?
<details><summary>Pista</summary>Falta el identificador de sesión.</details>
**3. Clasificar.** Para cada caso decí si es herramienta, recurso o prompt: "enviar un correo", "el contenido de un manual", "plantilla de reporte semanal".
<details><summary>Pista</summary>¿Quién decide usarlo: modelo, aplicación o persona?</details>
**4. Escribir una descripción.** Redactá la descripción de una herramienta `buscar_cliente` para que un modelo sepa cuándo usarla y cuándo no.
**5. stdio.** Explicá por qué un `print()` en un servidor stdio lo rompe.
**6. Elegir transporte.** Para un servidor que n8n debe usar, ¿stdio o HTTP? ¿Por qué?
**7. Versión.** Anotá qué versión de protocolo negoció tu servidor y qué cambia en la `2026-07-28`.

## Proyecto integrador
Diseñá en papel (sin código) un servidor MCP para tu propio problema: 2 herramientas, 1 recurso y 1 prompt, con descripción y esquema de cada una. Después construilo con *FastMCP*.

## Autoevaluación
- ¿Qué problema M×N resuelve MCP?
- ¿Diferencia entre host, cliente y servidor?
- ¿Por qué la descripción de una herramienta es parte de su diseño?
- ¿Qué es un error `isError: true` y para qué sirve?
- ¿Por qué no hay que aceptar tokens emitidos para otro servidor?

## Ver también
- [FastMCP](../fastmcp/README.md)
