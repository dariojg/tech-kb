# Práctica del SDK de TypeScript

## Ejercicios
**1.** Armá un proyecto nuevo con `"type": "module"` e instalá el servidor, el cliente y `zod`.
**2.** Una herramienta `sumar` con esquema Zod. Probala con un cliente propio.
**3.** Agregale límites (`min`, `max`) y comprobá el `isError`.
<details><summary>Pista</summary>El rechazo llega como resultado con `isError: true`.</details>
**4.** Pasalo a HTTP con `createMcpHandler` y llamalo con `curl`.
**5.** Verificalo con el Inspector en modo CLI.
**6.** Escribí el mismo servidor en FastMCP y comparalo línea por línea.
**7.** Conectalo a Claude Code.

## Proyecto integrador
Un servidor para tu problema propio en TypeScript, con una prueba que use el cliente del SDK y falle si cambia el esquema.

## Autoevaluación
- ¿Qué tres partes tiene `registerTool`?
- ¿Por qué la fábrica de HTTP corre en cada pedido y qué implica para el estado?
- ¿Cómo se informa un argumento inválido?
- ¿Cuándo elegirías este SDK en vez de FastMCP?
