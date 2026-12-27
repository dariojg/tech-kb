# Quick start: Google Sheets en n8n

Objetivo: que un envío de formulario agregue una fila a una hoja de Google.

## Requisitos
- n8n funcionando (el quick start de *n8n*).
- Una cuenta de Google.

## 1. Preparar la hoja
Creá una hoja con una pestaña llamada `pedidos` y esta primera fila: `nombre | cantidad | fecha`. Copiá el ID del documento desde su dirección (`docs.google.com/spreadsheets/d/<ID>/edit`).

## 2. Crear la credencial de Google
Es el paso más largo; seguilo en `conceptos.md`, sección 7 (Google Cloud Console: habilitar Sheets API y Drive API, crear el cliente OAuth con la URL de redirección que muestra n8n, y autorizar con tu cuenta).

## 3. Importar el flujo
```bash
cd automatizacion/google-sheets/ejemplos/registro-de-pedidos
n8n import:workflow --input=registro-en-hoja.json
```
En el editor: abrí el nodo "Agregar fila", reemplazá `REEMPLAZAR_POR_EL_ID_DE_TU_HOJA` por tu ID y elegí tu credencial.

## 4. Hola mundo
Publicá el flujo y abrí el formulario `http://localhost:5678/form/pedido-hoja`. Enviá un pedido: aparece una fila nueva en la hoja.

## Siguiente paso
`conceptos.md`, `ejemplos/registro-de-pedidos/README.md` y `practica.md`.

## Ver también
- [El quick start de n8n](../n8n/quickstart.md)
