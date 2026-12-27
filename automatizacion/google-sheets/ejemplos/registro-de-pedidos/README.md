# Registro de pedidos en una hoja

## Escenario
Cada pedido que llega por el formulario debe quedar como una fila en una hoja que el equipo ve y edita.

## Archivo
- `registro-en-hoja.json`: Form Trigger → Google Sheets (Append Row) con las columnas `nombre`, `cantidad` y `fecha`.

## Antes de usarlo
1. Creá una hoja de Google con una pestaña llamada `pedidos` y esta primera fila: `nombre | cantidad | fecha`.
2. Copiá el ID del documento desde su URL y reemplazá `REEMPLAZAR_POR_EL_ID_DE_TU_HOJA` en el JSON.
3. En n8n, creá la credencial de Google (ver los conceptos de *Google Sheets en n8n*, sección 7) y asignala al nodo "Agregar fila".

## Importarlo
```bash
n8n import:workflow --input=registro-en-hoja.json
```
Resultado: `Successfully imported 1 workflow`. n8n reconoce el nodo (`n8n-nodes-base.googleSheets`, versión 4.7, operación `append`).

## Probarlo
Con la credencial asignada y el flujo publicado, completá el formulario en `http://localhost:5678/form/pedido-hoja`. Debería aparecer una fila nueva en la hoja.

## Qué mirar
- `columns.value`: cada columna se arma con una expresión. `fecha` usa `{{ $now.toFormat('yyyy-MM-dd HH:mm') }}`.
- `documentId` por ID y `sheetName` por nombre.
- El flujo no se puede ejecutar sin la credencial: el JSON no la incluye a propósito, para poder compartirlo sin exponer nada.

## Variaciones
- Cambiá la operación a **Append or Update Row** y elegí `nombre` como columna clave.
- Agregá un segundo nodo **Get Row(s)** que lea los pedidos de una persona.
- Usá la hoja como registro de ejecuciones de un agente.

## Ver también
- [Los conceptos de Google Sheets en n8n](../../conceptos.md)
