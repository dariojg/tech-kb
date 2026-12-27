# Práctica de formularios y chat en n8n

## Ejercicios
**1.** Importá y publicá `formulario-pedido.json`. Completalo desde el navegador y verificá el archivo de registro.
**2.** Agregá un campo "correo" de tipo email y usalo en el comando registrado.
**3.** Enviá el formulario con `curl` y comprobá que el nombre de cada campo llega con su etiqueta, no con `field-0`.
<details><summary>Pista</summary>Mirá la salida del nodo "Calcular total" en la pestaña de ejecuciones.</details>
**4.** Probá la URL de prueba del formulario desde el editor y compará con la de producción.
**5.** Importá y publicá `chat-eco.json` y conversá con él. Mandá dos mensajes con el mismo `sessionId` y dos con distinto.
**6.** Cambiá `responseMode` y el campo de salida (`output` → `respuesta`): ¿qué recibe el chat?
**7.** Reemplazá el nodo de respuesta por un AI Agent con memoria (ver los conceptos de *n8n*).
**8.** Agregá autenticación Basic al formulario y probá sin credencial.
**9.** Intentá una inyección: enviá un nombre como `x; echo hackeado` y observá qué ocurre en el archivo. Corregí el flujo para que no pase.
<details><summary>Pista</summary>No pases datos de la persona a un comando de shell; guardalos con un nodo que no interprete texto (una hoja, un archivo con otro nodo).</details>

## Proyecto integrador
Un formulario que recibe un pedido, lo guarda en una hoja y responde por chat con el estado, con aprobación humana cuando el monto supere un límite (nodo Wait).

## Autoevaluación
- ¿Qué diferencia hay entre un Webhook y un Form Trigger?
- ¿Qué campo devuelve el Chat Trigger a la persona?
- ¿Para qué sirve `sessionId`?
- ¿Por qué un chat público puede costar dinero?
- ¿Qué riesgo trae pasar el texto de un formulario a un comando?

## Ver también
- [Los conceptos de n8n](../n8n/conceptos.md)
