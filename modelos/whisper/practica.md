# Práctica de Whisper

## Ejercicios
**1.** Instalá `faster-whisper` y transcribí `frase.wav`.
<details><summary>Pista</summary>Si falla con `metadata_errors`, instalá `av<19`.</details>
**2.** Grabá tu voz diciendo una frase con un nombre propio y un número. Transcribí con `tiny` y con `small`. ¿Qué cambió?
**3.** Grabá lo mismo con ruido de fondo. ¿Qué tamaño hace falta para que salga bien?
**4.** Transcribí un silencio de 20 segundos. ¿Aparece texto inventado?
<details><summary>Pista</summary>Es la alucinación de un modelo generativo.</details>
**5.** Medí el tiempo con `tiny`, `base` y `small` y armá una tabla.
**6.** Generá subtítulos `.srt` desde los segmentos.
**7.** Encadená `modelos/kokoro/` y Whisper: texto → voz → texto. ¿El resultado es idéntico al original?

## Proyecto integrador
Un flujo que reciba una nota de voz, la transcriba localmente y guarde el texto en una hoja, como parte de tu problema propio.

## Autoevaluación
- ¿Por qué Whisper procesa ventanas de 30 segundos?
- ¿Qué se gana y qué se pierde con `int8`?
- ¿Por qué no hay que tomar la puntuación como fiel?
- ¿Qué NO hace Whisper que podrías necesitar en una reunión?
- ¿Cuándo conviene local y cuándo un servicio en la nube?
