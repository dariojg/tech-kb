# Conceptos de Google Sheets en n8n

## 1. El problema que resuelve
Tu sistema registra cada pedido, cada ejecución de un agente, cada evaluación. ¿Dónde? Una base de datos requiere instalar, configurar y aprender a consultar. Una **hoja de cálculo** ya la sabe usar todo el equipo: la abren, filtran, corrigen una celda, agregan un comentario. Para un sistema con personas en el medio es una forma de memoria **visible y editable por humanos**.

El flujo escribe en la hoja y la persona revisa o corrige en la misma hoja. No hay un panel para construir.

## 2. Cómo funciona por dentro
```text
nodo Google Sheets ─ credencial (permiso) ─► API de Google Sheets ─► tu hoja
  "agregá una fila: nombre=Ana, cantidad=3"        │ busca las columnas por el nombre de la fila 1
                                                    ▼ escribe los valores en la primera fila libre
```
- La **primera fila son los nombres de columna**: n8n las usa para saber en qué columna va cada dato.
- Para actuar sobre tu hoja, n8n necesita **permiso**, y esa es la parte más trabajosa: una credencial de Google (ver sección 7).
- Cada operación es una llamada a la API de Google; con muchos items, son muchas llamadas, con sus límites.

## 3. Un recorrido típico
1. Creás una hoja con la pestaña `pedidos` y los encabezados `nombre | cantidad | fecha`.
2. Configurás la credencial de Google en n8n.
3. Importás el flujo de ejemplo, reemplazás el identificador de tu hoja y lo publicás.
4. Completás el formulario: aparece una fila nueva.
5. Cambiás a "Append or Update" con una columna clave y comprobás que reenviar el mismo nombre no duplica la fila.

## 4. Qué operaciones hay
El nodo trabaja con dos recursos: el **documento** (crear, borrar) y la **hoja dentro del documento**:

| Operación | Qué hace |
|---|---|
| Append Row | Agrega una fila al final. |
| Update Row | Actualiza filas existentes; **no agrega** si no encuentra. |
| Append or Update Row | Actualiza la fila que coincide o, si no hay, agrega una. |
| Get Row(s) | Lee filas, con filtros opcionales. |
| Clear, Delete Rows or Columns | Limpiar o borrar. |

La diferencia entre las tres de escritura es lo que más confunde: **Append or Update** es el "upsert" que evita duplicados, y necesita una **columna clave** para decidir si la fila existe.

## 5. La primera fila son los encabezados
n8n trata la primera fila como nombres de columna. Al mapear datos, el nombre de columna es el nombre del campo. Dos modos de mapeo:
- **Manual:** elegís qué valor va a cada columna con expresiones (como en el ejemplo).
- **Automático:** los nombres de los campos de entrada deben coincidir con los de las columnas.

Si el flujo trae un campo que no existe como columna, por defecto **se crea una columna nueva**; podés ignorarlo o dar error.

## 6. Cómo se elige el documento y la hoja
Por lista (desde tu cuenta), por URL o por **ID**. El ID está en la dirección:
```text
https://docs.google.com/spreadsheets/d/<ESTE_ES_EL_ID>/edit#gid=0
```
La hoja se elige por lista, URL, `gid` o nombre. El ejemplo usa el ID del documento y el nombre de la hoja (`pedidos`).

## 7. Autenticación: la parte difícil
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

## 8. Tu hoja como base de datos: tres hábitos
- **Una fila, un hecho.** Una fila por pedido, no pedidos en columnas.
- **Una columna clave** (un ID) si vas a actualizar.
- **Una pestaña de registro** donde el flujo solo agrega, y otra donde la persona trabaja: así no se pisan.

## 9. Límites a tener presentes
- La hoja es lenta y limitada comparada con una base de datos real; sirve para decenas o cientos de filas por ejecución, no para millones.
- Las cuotas de la API de Google existen y se aplican por proyecto.
- `Use Append` es más rápido, pero puede desalinear datos si hay huecos en la hoja.
- Una hoja compartida es un secreto: quien la ve, ve los datos.

## 10. Como registro de evaluaciones
En el diseño de la materia, la evaluación del sistema se hace con un flujo y una hoja: cada ejecución agrega una fila (fecha, consigna, resultado, puntaje) y la hoja muestra la evolución. La página de evaluaciones nativas de n8n no aclara si están disponibles en la edición gratuita; una hoja es una alternativa que no depende de eso.

## Decisiones y trampas de diseño
- **Dos pestañas, dos roles.** Una pestaña de **registro** donde el flujo solo agrega, y otra donde la **persona trabaja** (corrige, aprueba, comenta). Si ambos escriben en la misma, se pisan.
- **Append o Update.** Registrar eventos (cada ejecución es una fila nueva) es Append. Mantener una fila por cosa (un cliente, un pedido) y actualizarla es Append or Update con una columna clave. Elegir mal duplica o pierde datos.
- **La hoja no es una base de datos.** Sirve para decenas o cientos de filas por ejecución y para que personas la miren. Para volumen o consultas complejas, cambiá de herramienta.
- **La credencial es lo difícil.** Casi todo el tiempo perdido con este nodo es la autenticación de Google. OAuth2 con tu cuenta para empezar; cuenta de servicio para flujos que corren sin que nadie esté. La app OAuth en modo de prueba pierde la autorización a los siete días.
- **La hoja es un secreto compartido.** Quien tiene acceso ve los datos: no pongas ahí lo que no quieras que vea todo el equipo.
- **Los encabezados no se tocan.** Renombrar una columna en la hoja rompe el mapeo del flujo.

## Siguiente paso
`ejemplos/registro-de-pedidos/`.
