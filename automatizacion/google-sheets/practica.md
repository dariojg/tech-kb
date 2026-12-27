# Práctica de Google Sheets en n8n

## Ejercicios
**1.** Creá una hoja `pedidos` con encabezados `nombre | cantidad | fecha` y copiá su ID.
**2.** Configurá la credencial OAuth2 siguiendo la sección 7 de `conceptos.md`. Anotá cada paso que te trabó.
<details><summary>Pista</summary>Revisá que la URL de redirección que registraste en Google sea idéntica a la de n8n.</details>
**3.** Importá `registro-en-hoja.json`, asignale la credencial y probá el formulario.
**4.** Cambiá a **Append or Update Row** con `nombre` como clave. Enviá dos veces el mismo nombre: ¿cuántas filas hay?
**5.** Agregá un campo al formulario que no exista como columna y observá qué hace n8n.
**6.** Leé las filas con **Get Row(s)** filtrando por nombre; probá con varias coincidencias.
**7.** Repetí la autenticación con una cuenta de servicio y compartí la hoja con su correo.
**8.** Diseñá una hoja de evaluación: columnas, qué agrega el flujo y qué completa una persona.

## Proyecto integrador
Un flujo que ejecute tu sistema contra diez consignas de prueba y registre en una hoja la consigna, el resultado y un puntaje, con una pestaña de resumen.

## Autoevaluación
- ¿Qué diferencia hay entre Update Row y Append or Update Row?
- ¿Por qué la primera fila importa?
- ¿Qué pasa a los siete días con una app OAuth en modo de prueba?
- ¿Cuándo preferís una cuenta de servicio?
- ¿Qué límites tiene una hoja como base de datos?
