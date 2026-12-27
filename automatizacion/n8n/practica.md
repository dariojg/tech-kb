# Práctica de n8n

Hacelos en orden. Las pistas están escondidas.

## Ejercicios

**1. Levantar n8n.** Instalalo, arrancalo y abrí la interfaz.
<details><summary>Pista</summary>Mirá `referencia.md`, sección Instalación. Si no arranca, `problemas.md`.</details>

**2. Importar y ejecutar `flujo-basico`.** Primero sin habilitar Execute Command y anotá el error. Después habilitado.
<details><summary>Pista</summary>La variable es `NODES_EXCLUDE`.</details>

**3. Predecir.** Sin ejecutar: si el Code node devolviera 5 items en vez de 3, ¿cuántas veces corre el comando?
<details><summary>Pista</summary>Un item, una ejecución.</details>

**4. Cambiar el campo.** Sumá un campo `mayusculas` con `{{ $json.texto.toUpperCase() }}` y usalo en el comando.

**5. Webhook.** Reemplazá el disparador por un Webhook POST y mandale JSON con `curl`.
<details><summary>Pista</summary>Usá la URL de prueba mientras escuchás el evento en el editor.</details>

**6. Pausa con persona.** Agregá un nodo Wait que retome por llamada a su URL y retomalo con `curl`.

**7. Exportar.** Exportá el flujo, guardalo en git y reimportalo en otra carpeta de datos.

## Proyecto integrador
Un flujo que recibe un texto por Webhook, calcula su largo, espera aprobación manual (Wait) y recién entonces escribe el resultado.

## Autoevaluación
- ¿Qué es un item y por qué importa?
- ¿Qué diferencia hay entre la URL de prueba y la de producción de un Webhook?
- ¿Por qué un MCP para n8n tiene que ir por HTTP?
- ¿Qué cambió en n8n 2.0 respecto de Execute Command?
- ¿Dónde se guardan las claves de API y por qué no dentro del flujo?
