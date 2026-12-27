# Práctica de MCP Apps

## Ejercicios
**1.** Corré `ejemplos/reloj-app/src/probar.ts` y explicá cada línea de salida.
**2.** Cambiá el HTML (otro color, otro texto) y verificá que `probar.ts` entrega el cambio.
**3.** Sumá un parámetro a la herramienta y una entrada de texto en la interfaz.
<details><summary>Pista</summary>El argumento va dentro de `arguments` en `tools/call`.</details>
**4.** Creá una herramienta solo para la interfaz (`visibility: ["app"]`) y comprobá que `listTools` del modelo ya no la ofrece donde corresponda.
**5.** Reescribí la interfaz con la clase `App` del paquete.
**6.** Declarale un dominio permitido en `_meta.ui.csp` y hacé que la interfaz consulte una API pública.
**7.** Diseñá en papel una interfaz de aprobación para un flujo tuyo: qué datos muestra, qué botones, qué pasa con cada uno.

## Proyecto integrador
Una herramienta que propone tres opciones (por ejemplo tres borradores de un texto) y una interfaz con tres botones. Elegir un botón llama a otra herramienta que registra la decisión.

## Autoevaluación
- ¿Cómo sabe el anfitrión qué interfaz le corresponde a una herramienta?
- ¿Por qué la interfaz solo se comunica por `postMessage`?
- ¿Qué diferencia hay entre `visibility: ["model"]` y `["app"]`?
- ¿Qué pasa si no declarás `csp`?
