# Práctica de apps de Slack

## Ejercicios
**1.** Creá un espacio de trabajo de prueba y una app con `chat:write`. Instalala y copiá el token de bot.
**2.** Publicá un mensaje con `curl` a `chat.postMessage`. Provocá `not_in_channel` y arreglalo.
<details><summary>Pista</summary>Invitá al bot al canal, o sumá `chat:write.public`.</details>
**3.** Corré `ejemplos/verificar-firma/probar.py` y explicá cada resultado.
**4.** Modificá la ventana de 5 minutos a 10 segundos y repetí la prueba del vector oficial: ¿qué pasa?
**5.** Cambiá un carácter del cuerpo en la prueba y comprobá que se rechaza.
**6.** Registrá tu receptor como URL de eventos (con túnel) y completá el desafío.
**7.** Hacé que el bot conteste cuando lo mencionan, respondiendo 200 primero y publicando después.
**8.** Probá Socket Mode y anotá qué dejás de necesitar.
**9.** Conectá el Slack Trigger de n8n.

## Proyecto integrador
Un agente que reciba una mención en un canal, trabaje con un modelo y publique el resultado en un hilo, con verificación de firma y sin superar los tres segundos de respuesta.

## Autoevaluación
- ¿Por qué se verifica la firma sobre el cuerpo crudo?
- ¿Qué pasa si tu receptor tarda más de tres segundos?
- ¿Cuándo conviene Socket Mode?
- ¿Por qué `chat.postMessage` puede fallar con respuesta 200?
- ¿Qué ocurre si activás la rotación de tokens con n8n?
