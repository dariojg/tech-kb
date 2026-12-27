# Conceptos de Whisper

## 0. El escenario
Grabaste una reunión de equipo o una entrevista con un cliente y necesitás el texto. Escribirlo a mano lleva horas. La **transcripción automática** (STT, speech-to-text) convierte audio en texto. Whisper es un modelo de reconocimiento de voz abierto que corre en tu máquina, así que el audio nunca sale de ella: importa cuando la grabación tiene información de un cliente.

## 0.1 Cómo funciona por dentro
```text
audio (.wav, .mp3) ─► ① se corta en ventanas de 30 s ─► ② se convierte en un espectrograma
      (una "foto" de qué frecuencias suenan en cada instante)
                              │
                              ▼ ③ el modelo lee el espectrograma y escribe el texto palabra por palabra
                              ▼ ④ devuelve segmentos con texto, inicio y fin, y el idioma detectado
```
- Es un modelo de **secuencia a secuencia**: lee una secuencia (el audio) y produce otra (el texto), con la misma idea de generar de a un token por vez que un modelo de lenguaje (ver `../../fundamentos/transformers/`).
- Por eso puede **equivocarse como un modelo de lenguaje**: inventar una palabra que no se dijo, sobre todo con ruido o silencios.
- `faster-whisper` es una reimplementación más rápida del mismo modelo. Los tamaños (`tiny`, `base`, `small`...) cambian velocidad y precisión: cuanto más grande, más preciso y más lento.

## 0.2 Un recorrido típico
1. Instalás `faster-whisper` y elegís un tamaño (`base` para empezar).
2. Le pasás un archivo de audio.
3. Obtenés el idioma detectado y una lista de segmentos con tiempos.
4. Revisás el texto (siempre hay errores de nombres propios y términos técnicos).
5. Lo usás: resumir con un modelo, buscar, subtitular. El ejemplo encadena esto con Kokoro para comprobar que la voz es inteligible.

## 1. Qué hace y cómo
Recibe audio y devuelve texto. Por dentro es un modelo del tipo codificador-decodificador (ver `fundamentos/transformers/`): convierte el audio en un espectrograma, lo codifica y genera el texto token por token, como un modelo de lenguaje condicionado al sonido.

Procesa el audio en **ventanas de 30 segundos** que se deslizan por el archivo. Por eso `transcribe()` lee el archivo entero y devuelve segmentos con marcas de tiempo.

## 2. Tamaños: la decisión principal
| Modelo | Parámetros | Memoria de video aprox. | Velocidad relativa |
|---|---|---|---|
| tiny | 39 M | ~1 GB | ~10x |
| base | 74 M | ~1 GB | ~7x |
| small | 244 M | ~2 GB | ~4x |
| medium | 769 M | ~5 GB | ~2x |
| large | 1550 M | ~10 GB | 1x |
| turbo | 809 M | ~6 GB | ~8x |

(Cifras del README de OpenAI, medidas en una GPU de centro de datos con voz en inglés.) Más grande es más preciso y más lento. `turbo` es una versión optimizada de `large` con poca pérdida de precisión; **no está entrenada para traducir**.

Existen versiones `.en` solo para inglés, que rinden mejor en los tamaños chicos. Para español usá las multilingües.

## 3. Idioma
Detecta el idioma sola, o se lo indicás. En el ejemplo, `language="es"` evita errores de detección. La tarea `translate` traduce al inglés, pero no con `turbo`.

## 4. Dos formas de usarlo
**Whisper original** (necesita `ffmpeg`):
```bash
pip install -U openai-whisper
whisper audio.mp3 --model turbo --language Spanish
```
```python
import whisper
model = whisper.load_model("turbo")
print(model.transcribe("audio.mp3")["text"])
```
**faster-whisper**, reimplementación con CTranslate2: más rápida y con menos memoria, y no necesita ffmpeg. Es la usada en `ejemplos/transcribir/`:
```python
modelo = WhisperModel("tiny", device="cpu", compute_type="int8")
segmentos, info = modelo.transcribe("frase.wav", language="es")
```
`compute_type="int8"` cuantiza los pesos (ver cuantización en `modelos/ollama/conceptos.md`): corre en CPU con menos memoria y algo menos de precisión.

## 5. Lo que se vio en la prueba
Se sintetizó la frase `"Hola. Este es un sistema inteligente que habla en español."` con Kokoro y se transcribió con `tiny` y con `base`:
```text
idioma: es (probabilidad 1.00) | duracion 3.4 s
[ 0.00 ->  3.36] Hola, este es un sistema inteligente que habla en español.
```
El texto es correcto con ambos modelos; cambió la puntuación ("Hola." → "Hola,"). Whisper decide la puntuación: si importa el texto exacto, **no la tomes como dato fiel**. Con audio limpio y sintético los modelos chicos alcanzan; con ruido, acentos o varias voces la diferencia entre tamaños crece, y ahí conviene probar `small` o más.

## 6. Qué no hace
- No separa quién habla (eso es *diarización*): Whisper solo transcribe.
- Puede **inventar texto** en silencios o ruido: es un modelo generativo y alucina (ver `fundamentos/alucinaciones-y-limites/`).
- No entiende el contenido: transcribir no es resumir ni analizar.

## 7. Dónde encaja en un sistema
Voz → Whisper → texto → agente (por ejemplo con `agentes/` o `automatizacion/n8n`) → texto → Kokoro → voz. Sirve para dictar tareas al sistema, transcribir reuniones o procesar notas de voz recibidas por Telegram.

## Siguiente paso
`ejemplos/transcribir/` y `practica.md`.
