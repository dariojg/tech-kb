# Referencia de Google Sheets en n8n

## Nodo
Tipo `n8n-nodes-base.googleSheets` (versión 4.7 en la prueba).

## Operaciones (recurso "hoja dentro del documento")
`append`, `appendOrUpdate`, `update`, `read` (Get Row(s)), `clear`, `delete`, `create`.

## Parámetros usados
```json
{
  "operation": "append",
  "documentId": { "__rl": true, "mode": "id", "value": "<ID>" },
  "sheetName":  { "__rl": true, "mode": "name", "value": "pedidos" },
  "columns": { "mappingMode": "defineBelow", "value": { "col": "={{ $json.campo }}" } }
}
```
Modos de selección: `list`, `url`, `id` (documento); `list`, `url`, `id` (gid), `name` (hoja).

## Opciones
Formato de celdas (por defecto, lo decide Google), ubicación de datos (fila de encabezado y primera fila de datos), manejo de campos extra (nueva columna, ignorar, error), qué hacer si un filtro tiene varias coincidencias.

## Credenciales de Google
- OAuth2 (una instalación propia requiere crear el cliente en Google Cloud): habilitar Sheets API y Drive API.
- Cuenta de servicio: `client_email`, `private_key` y compartir el archivo con ese correo.

## Alternativa
Para operaciones que el nodo no cubre, el nodo HTTP Request con credencial predefinida.
