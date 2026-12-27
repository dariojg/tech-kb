# Conceptos de Google Sheets en n8n

## 1. Qué operaciones hay
El nodo trabaja con dos recursos: el **documento** (crear, borrar) y la **hoja dentro del documento**:

| Operación | Qué hace |
|---|---|
| Append Row | Agrega una fila al final. |
| Update Row | Actualiza filas existentes; **no agrega** si no encuentra. |
| Append or Update Row | Actualiza la fila que coincide o, si no hay, agrega una. |
| Get Row(s) | Lee filas, con filtros opcionales. |
| Clear, Delete Rows or Columns | Limpiar o borrar. |

La diferencia entre las tres de escritura es lo que más confunde: **Append or Update** es el "upsert" que evita duplicados, y necesita una **columna clave** para decidir si la fila existe.

## 2. La primera fila son los encabezados
n8n trata la primera fila como nombres de columna. Al mapear datos, el nombre de columna es el nombre del campo. Dos modos de mapeo:
- **Manual:** elegís qué valor va a cada columna con expresiones (como en el ejemplo).
- **Automático:** los nombres de los campos de entrada deben coincidir con los de las columnas.

Si el flujo trae un campo que no existe como columna, por defecto **se crea una columna nueva**; podés ignorarlo o dar error.

## 3. Cómo se elige el documento y la hoja
Por lista (desde tu cuenta), por URL o por **ID**. El ID está en la dirección:
```text
https://docs.google.com/spreadsheets/d/<ESTE_ES_EL_ID>/edit#gid=0
```
La hoja se elige por lista, URL, `gid` o nombre. El ejemplo usa el ID del documento y el nombre de la hoja (`pedidos`).

## 4. Autenticación: la parte difícil
Hay dos caminos.

### OAuth2 (recomendado por la documentación)
La documentación indica que la opción administrada es solo de n8n Cloud; **en una instalación propia hay que crear tu propio acceso**:
1. Crear un proyecto en Google Cloud Console.
2. Habilitar la **API de Google Sheets** y la **API de Google Drive** (esta última es necesaria para trabajar con documentos).
3. Configurar la pantalla de consentimiento (nombre de la app, correo de soporte, audiencia).
4. Crear credenciales de tipo **ID de cliente OAuth**, aplicación web, y pegar la **URL de redirección** que muestra n8n.
5. Pegar el ID y el secreto del cliente en n8n y elegir "Sign in with Google".

La URL de redirección de una instalación local tiene esta forma: `http://localhost:5678/rest/oauth2-credential/callback`. La documentación aclara que Google acepta `localhost` en desarrollo, así que **no hace falta un dominio público** para tu n8n local; usá exactamente la URL (protocolo y puerto) que muestra tu credencial.

Si la app queda en modo de **prueba**, solo pueden ingresar los usuarios de prueba que agregues, y el consentimiento y los tokens vencen a los siete días: hay que volver a autorizar. Errores típicos: `redirect_uri_mismatch` (la URL no coincide con la registrada) e `invalid_client` (ID o secreto mal).

### Cuenta de servicio
Una "cuenta robot" con su propio correo y una clave JSON. No hay pantalla de consentimiento ni vencimiento semanal. Pasos: crear la cuenta, generar una clave JSON, copiar `client_email` y `private_key` en n8n, y **compartir la hoja con ese correo** (Editor para escribir). Limitación documentada: las cuentas de servicio creadas después del 15 de abril de 2025 no acceden a "Mi unidad", solo a archivos compartidos con ellas.

Elegir: OAuth2 para empezar (usás tu propia hoja); cuenta de servicio para un flujo que va a correr sin que nadie esté.

## 5. Tu hoja como base de datos: tres hábitos
- **Una fila, un hecho.** Una fila por pedido, no pedidos en columnas.
- **Una columna clave** (un ID) si vas a actualizar.
- **Una pestaña de registro** donde el flujo solo agrega, y otra donde la persona trabaja: así no se pisan.

## 6. Límites a tener presentes
- La hoja es lenta y limitada comparada con una base de datos real; sirve para decenas o cientos de filas por ejecución, no para millones.
- Las cuotas de la API de Google existen y se aplican por proyecto.
- `Use Append` es más rápido, pero puede desalinear datos si hay huecos en la hoja.
- Una hoja compartida es un secreto: quien la ve, ve los datos.

## 7. Como registro de evaluaciones
En el diseño de la materia, la evaluación del sistema se hace con un flujo y una hoja: cada ejecución agrega una fila (fecha, consigna, resultado, puntaje) y la hoja muestra la evolución. La página de evaluaciones nativas de n8n no aclara si están disponibles en la edición gratuita; una hoja es una alternativa que no depende de eso.

## Siguiente paso
`ejemplos/registro-de-pedidos/`.
