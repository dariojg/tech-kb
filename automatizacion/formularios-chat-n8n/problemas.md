# Problemas conocidos de formularios y chat en n8n

## El formulario no aparece (404)
El flujo no está publicado, o falta `webhookId` en el nodo. Publicalo con `n8n publish:workflow` y reiniciá `n8n start` si estaba apagado.

## Los datos no se ven en el editor
La URL de producción no muestra datos en el editor: mirá la pestaña de ejecuciones.

## "workflow could not be started"
Con "cargar sesión previa" activado, falta o está mal configurado el nodo de memoria.

## El chat responde con el objeto completo
El último nodo no tiene un campo `output` o `text`.

## Un chat público consume ejecuciones
Cada mensaje es una ejecución: una conversación de 10 mensajes son 10.

## Execute Command no existe
Desde n8n 2.0 está deshabilitado: `NODES_EXCLUDE='[]'`. Ver los problemas conocidos de *n8n*.

## Inyección de comandos
Texto de una persona dentro de un comando de shell. No lo hagas con datos externos.

## HTML en descripciones
Se eliminan `script`, `style`, `input`, `form` y `button`.

## Cookies y formularios detrás de un proxy con autenticación
La página corre en un entorno aislado y no envía cookies al enviar: usá un nombre de host aparte.

## Ver también
- [Los problemas conocidos de n8n](../n8n/problemas.md)
