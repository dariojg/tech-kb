# Conceptos de Kokoro

## 0. El escenario
Tu sistema genera un resumen diario y querés que te lo lea una voz mientras desayunás, sin mandar el texto a ningún servicio de internet y sin pagar por cada frase. Eso es **síntesis de voz local** (TTS, text-to-speech): texto entra, audio sale, todo en tu máquina.

Kokoro es un modelo de síntesis de voz **chico**: según su documentación tiene 82 millones de parámetros, órdenes de magnitud menos que un modelo de lenguaje, lo que le permite correr en una CPU común. La contracara es que ofrece menos expresividad y menos voces que un servicio de pago (ver `../elevenlabs/`).

## 0.1 Cómo funciona por dentro
```text
"Hola, ¿cómo estás?"
        │  ① texto → fonemas   (espeak-ng / misaki: cómo suena cada palabra en ese idioma)
        ▼
 /ˈola ˈkomo esˈtas/
        │  ② fonemas + voz elegida → modelo (StyleTTS 2 con decodificador iSTFTNet)
        ▼
 onda de sonido (muestras numéricas, 24000 por segundo)
        │  ③ guardar como .wav
        ▼
     frase.wav
```
- **Por qué hay un paso de fonemas:** escribir y pronunciar no coinciden. "ll" suena distinto según el idioma. Un componente especializado convierte el texto a sonidos antes de que el modelo genere nada.
- **Qué es una "voz":** un conjunto de números que describe el timbre y el estilo. Elegir `ef_dora` es cargar esa descripción; el modelo es el mismo para todas las voces.
- **Qué es el audio resultante:** una lista de números (la amplitud de la onda, 24 000 veces por segundo). Un archivo `.wav` es esa lista con un encabezado.

## 0.2 Un recorrido típico
1. Descargás el modelo y las voces una sola vez (unos 350 MB en total).
2. Le pasás un texto, la voz `ef_dora` y el idioma `es`.
3. Obtenés las muestras y la frecuencia, y las guardás en un `.wav`.
4. **Verificás sin escuchar:** se pasó el audio por Whisper (`../whisper/`) y devolvió el mismo texto. Es una forma barata de comprobar que la voz es inteligible.
5. Para textos largos, dividís en frases: el modelo rinde mejor con fragmentos cortos y los une después.

## 1. Cómo se convierte texto en voz
1. **Texto → fonemas.** "hola" no se pronuncia como se escribe en todos los idiomas; un componente de fonetización (`espeak-ng` o `misaki`) pasa el texto a sonidos.
2. **Fonemas → audio.** El modelo (arquitectura StyleTTS 2 con iSTFTNet, solo decodificador) genera la onda.

Con 82 millones de parámetros es mucho más chico que un modelo de lenguaje, y por eso corre en una CPU común.

## 2. Voces e idiomas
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

La lista de voces aclara que el soporte en idiomas distintos del inglés es más limitado, y que la mayoría de las voces rinden mejor con fragmentos de unos 100 a 200 tokens: **dividí los textos largos**.

## 3. Dos formas de usarlo
- **Paquete `kokoro`** (con PyTorch): `KPipeline(lang_code='e')`.
- **`kokoro-onnx`** (sin PyTorch, más liviano): se descargan dos archivos (el modelo `.onnx`, de unos 325 MB en la prueba, y las voces, de unos 28 MB). Es el del ejemplo.

```python
kokoro = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
muestras, frecuencia = kokoro.create(texto, voice="ef_dora", speed=1.0, lang="es")
sf.write("frase.wav", muestras, frecuencia)      # 24000 Hz
```
`create` devuelve un arreglo de muestras y la frecuencia. `speed` ajusta la velocidad.

## 4. Lo que se vio en la prueba
Con la voz `ef_dora` y la frase "Hola. Este es un sistema inteligente que habla en español." se generaron 3,4 segundos a 24000 Hz. Se pasó por Whisper y volvió el mismo texto: es una forma barata de **verificar que la voz es inteligible** sin escucharla.

## 5. Licencias
Los pesos son Apache 2.0, de uso libre. Pero `espeak-ng` y `phonemizer`, que usa la fonetización, son **GPL 3.0**. Si distribuís un producto, revisá qué se incluye.

## 6. Cuándo conviene y cuándo no
- **Sí:** prototipos, notas de voz, accesibilidad, sistemas que no pueden enviar texto afuera.
- **Considerá otra opción** si necesitás voces con mucha expresividad o clonar una voz: ver `modelos/elevenlabs/`.

## Siguiente paso
`ejemplos/sintetizar/`.
