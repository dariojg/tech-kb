# Conceptos de Kokoro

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
