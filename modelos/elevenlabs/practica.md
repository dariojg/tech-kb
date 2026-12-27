# Práctica de ElevenLabs

## Ejercicios
**1.** Creá una cuenta con el nivel gratuito y generá una clave. Guardala en una variable de entorno, no en un archivo del repositorio.
**2.** Generá una frase con `hablar.py` y escuchala.
**3.** Generá la misma con `modelos/kokoro/` y comparalas.
**4.** Probá tres voces distintas y describí cuándo usarías cada una.
**5.** Transcribí un mismo audio con Whisper y con el servicio de voz a texto. Compará el manejo de varios hablantes.
**6.** Revisá la política de datos del servicio y escribí qué tipo de contenido **no** enviarías.
**7.** Conectá el servidor MCP (el alojado o el local) a tu agente y pedile que genere un audio.
**8.** Calculá cuántos caracteres consume un guion de 2 minutos.

## Proyecto integrador
Un flujo que reciba un texto, lo sintetice con voz local por defecto y use ElevenLabs solo para las piezas finales, con un límite de gasto.

## Autoevaluación
- ¿Qué ganás y qué cedés al pasar de local a servicio?
- ¿Por qué la clave va en una variable de entorno?
- ¿Qué es un MCP puente y qué riesgo trae depender de uno?
- ¿Qué funciones del servicio no tiene Whisper?
