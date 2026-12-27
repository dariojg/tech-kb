# Problemas conocidos de Google Sheets en n8n

## `redirect_uri_mismatch`
La URL registrada en Google no coincide con la de la credencial de n8n (protocolo, puerto y ruta incluidos).

## `invalid_client`
ID o secreto del cliente incorrectos.

## La autorización vence a los siete días
La app OAuth externa en modo de prueba. Publicala o usá una cuenta de servicio.

## La cuenta de servicio no ve la hoja
Falta compartirla con el correo de la cuenta de servicio. Y las cuentas creadas después del 15 de abril de 2025 no acceden a "Mi unidad".

## Datos desalineados
`Use Append` con huecos en la hoja. Desactivalo o limpiá la hoja.

## Se duplican filas
Usaste Append en vez de Append or Update, o no definiste columna clave.

## Aparece una columna nueva inesperada
Un campo de entrada sin columna. Configurá el manejo de campos extra.

## Falta habilitar Drive API
La documentación indica habilitar también Drive API para trabajar con documentos.

## El flujo importado no corre
El JSON no incluye credenciales: asignalas en cada nodo.
