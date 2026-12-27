# Práctica del A2A Inspector

## Ejercicios
**1.** Instalá el Inspector con `go install` (o bajá el binario).
<details><summary>Pista</summary>`go install github.com/a2aproject/a2a-inspector@v1.0.0-alpha.2`</details>
**2.** Conectalo al agente de resumen y revisá la validación de la tarjeta.
**3.** Quitale un campo obligatorio a la tarjeta y mirá qué marca.
**4.** Mandá un mensaje desde el chat y encontralo en la pestaña de tráfico.
**5.** Reenviá una petición editada con un método inexistente.
**6.** Probalo con autenticación: poné un token en `--auth` y hacé que tu agente lo exija.

## Proyecto integrador
Una lista de verificación de tu agente: tarjeta válida, respuesta correcta, error claro ante un mensaje inválido, y cancelación; cada punto comprobado con el Inspector.

## Autoevaluación
- ¿Qué diferencia hay con el MCP Inspector?
- ¿Para qué sirve el token de la URL?
- ¿Por qué no usar `localhost` dentro de Docker?
- ¿Qué se envía a Gemini si activás el agente anfitrión?
