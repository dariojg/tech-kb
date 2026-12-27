# Conceptos de Kokoro

## 1. El problema que resuelve
Tu sistema genera un resumen diario y querés que te lo lea una voz mientras desayunás. O necesitás audio para accesibilidad, o notas de voz para un prototipo. No querés mandar el texto a ningún servicio de internet, ni pagar por cada frase. Eso es **síntesis de voz local** (TTS, *text-to-speech*): entra texto, sale audio, todo en tu máquina.

Kokoro es un modelo de síntesis de voz **chico**: según su documentación tiene 82 millones de parámetros, órdenes de magnitud menos que un modelo de lenguaje, lo que le permite correr en una CPU común. La contracara es que ofrece menos expresividad y menos voces que un servicio de pago (ver el tema *ElevenLabs*). Es la opción de privacidad y costo cero; no la de máxima calidad.

## 2. Cómo funciona por dentro
```text
"Hola, ¿cómo estás?"
        │  ① texto → fonemas   (espeak-ng / misaki: cómo suena cada palabra en ese idioma)
        ▼
 /ˈola ˈkomo esˈtas/
        │  ② fonemas + voz elegida → modelo (StyleTTS 2 con decodificador iSTFTNet)
        ▼
 onda de sonido: muestras numéricas, 24000 por segundo
        │  ③ guardar como .wav
        ▼
     frase.wav
```
- **Por qué hay un paso de fonemas.** Escribir y pronunciar no coinciden, y menos entre idiomas: "ll" o "j" suenan distinto en español, inglés y francés. Un componente especializado convierte el texto a **sonidos** antes de que el modelo genere nada. Es una de las razones por las que Kokoro necesita saber el **idioma** (`lang`).
- **Qué es una "voz".** Un conjunto de números que describe el timbre y el estilo. Elegir `ef_dora` es cargar esa descripción; el **modelo es el mismo** para todas las voces. Cambiar de voz no cambia el modelo ni la velocidad.
- **Qué es el audio resultante.** Una lista de números: la amplitud de la onda, 24 000 veces por segundo. Un archivo `.wav` es esa lista con un encabezado que dice la frecuencia. Por eso `create` devuelve dos cosas: las muestras y la frecuencia.

## 3. Voces e idiomas
Cada voz es un identificador: `ef_dora`, `em_alex`, `af_heart`. La primera letra indica el idioma y la segunda el género (`f`/`m`):

| Código | Idioma | Ejemplos de voces |
|---|---|---|
| `a` | inglés americano | `af_heart`, `am_adam` |
| `b` | inglés británico | `bf_emma`, `bm_george` |
| `e` | **español** | `ef_dora`, `em_alex`, `em_santa` |
| `f` | francés | `ff_siwis` |
| `i` | italiano | `if_sara`, `im_nicola` |
| `p` | portugués de Brasil | `pf_dora`, `pm_alex` |
| `h`, `j`, `z` | hindi, japonés, chino | varias |

La lista de voces aclara que el soporte en idiomas distintos del inglés es más limitado, y que la mayoría de las voces rinden mejor con fragmentos de unos 100 a 200 tokens. **Dividí los textos largos** en frases y unilas después: es la causa más común de que una lectura larga suene mal en el medio.

## 4. Dos formas de usarlo
- **Paquete `kokoro`** (con PyTorch): `KPipeline(lang_code='e')`. Más pesado.
- **`kokoro-onnx`** (sin PyTorch, más liviano): se descargan dos archivos, el modelo `.onnx` (unos 325 MB en la prueba) y las voces (unos 28 MB). Es el del ejemplo.

```python
kokoro = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
muestras, frecuencia = kokoro.create(texto, voice="ef_dora", speed=1.0, lang="es")
sf.write("frase.wav", muestras, frecuencia)      # 24000 Hz
```
`speed` ajusta la velocidad (1.0 es la normal). Los archivos del modelo no se versionan en el repositorio: se descargan una vez y se ignoran con `.gitignore`.

## 5. Un recorrido concreto y cómo verificar sin escuchar
1. Texto: "Hola. Este es un sistema inteligente que habla en español."
2. Se sintetizó con la voz `ef_dora` y `lang="es"`: salieron **3,4 segundos** de audio a 24000 Hz.
3. Para comprobar que se entiende **sin escucharlo**, se pasó por Whisper y devolvió el mismo texto.

Esa cadena (voz sintetizada → transcripción → comparar texto) es un método de prueba automática útil: si un sistema genera audio, podés verificar su inteligibilidad con código.

## 6. Licencias
Los pesos del modelo son Apache 2.0, de uso libre. Pero `espeak-ng` y `phonemizer`, que usa la fonetización, son **GPL 3.0**. Si distribuís un producto que los incluye, revisá qué obligaciones traen.

## 7. Cuándo conviene y cuándo no
- **Sí:** prototipos, notas de voz, accesibilidad, sistemas que no pueden enviar texto afuera, volumen alto de audio simple.
- **Considerá otra opción** si necesitás voces con mucha expresividad, emociones o **clonar una voz**: ver el tema *ElevenLabs*.
- **Decisión típica en un sistema:** Kokoro para lo cotidiano y privado; un servicio para la pieza final donde la voz importa.

## Siguiente paso
`ejemplos/sintetizar/`.

## Ver también
- [ElevenLabs](../elevenlabs/README.md)
- [Whisper](../whisper/README.md)
