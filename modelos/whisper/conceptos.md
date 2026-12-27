# Conceptos de Whisper

## 1. El problema que resuelve
Grabaste una reunión de equipo, una entrevista con un cliente o una nota de voz, y necesitás el texto. Escribirlo a mano lleva horas. La **transcripción automática** (STT, *speech-to-text*) convierte audio en texto. Whisper es un modelo de reconocimiento de voz abierto que corre **en tu máquina**: el audio nunca sale de ella, lo que importa cuando la grabación tiene información de un cliente.

Whisper hace una sola cosa, y conviene tener claro el límite: **transcribe**; no resume, no analiza, no identifica quién habla. Lo que hagas con el texto es otro paso del sistema.

## 2. Cómo funciona por dentro
```text
audio (.wav, .mp3)
   │ ① se corta en ventanas de 30 segundos que se deslizan por el archivo
   ▼
espectrograma: una "foto" de qué frecuencias suenan en cada instante
   │ ② un codificador lo convierte en una representación interna
   ▼
   │ ③ un decodificador escribe el texto token por token,
   │    como un modelo de lenguaje condicionado por el sonido
   ▼
segmentos con texto, inicio y fin, y el idioma detectado
```
Por dentro es un modelo del tipo **codificador-decodificador** (ver el tema *Transformers*). La idea central: la parte de generar texto es igual que en un modelo de lenguaje, solo que lo que la guía no es un prompt sino el audio.

Dos consecuencias importantes de esto:
- **Puede inventar texto.** Es un modelo generativo: ante silencio, ruido o música puede escribir palabras que nadie dijo (ver el tema *Alucinaciones y límites*). Siempre revisá.
- **Decide la puntuación y las mayúsculas.** No son parte del audio; las infiere. Por eso dos modelos pueden dar el mismo texto con puntuación distinta.

## 3. Tamaños: la decisión principal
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

Cómo elegir: empezá por `base` o `small`. Si el audio es limpio y habla una sola persona, alcanza. Si hay ruido, acentos marcados o varias voces superpuestas, subí de tamaño.

## 4. Idioma
Detecta el idioma sola, o se lo indicás. En el ejemplo, `language="es"` evita errores de detección en audios cortos o dudosos. La tarea `translate` traduce **al inglés** (no a otros idiomas), y no está disponible con `turbo`.

## 5. Dos formas de usarlo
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
**faster-whisper**, una reimplementación con CTranslate2: más rápida, con menos memoria, y no necesita ffmpeg. Es la usada en `ejemplos/transcribir/`:
```python
modelo = WhisperModel("tiny", device="cpu", compute_type="int8")
segmentos, info = modelo.transcribe("frase.wav", language="es")
```
`compute_type="int8"` cuantiza los pesos (ver cuantización en los conceptos de *Ollama*): corre en CPU con menos memoria y algo menos de precisión.

## 6. Un recorrido concreto
1. Se sintetizó la frase `"Hola. Este es un sistema inteligente que habla en español."` con Kokoro.
2. Se transcribió con `tiny` y con `base`:
```text
idioma: es (probabilidad 1.00) | duracion 3.4 s
[ 0.00 ->  3.36] Hola, este es un sistema inteligente que habla en español.
```
3. Qué se aprende: el texto es correcto con ambos modelos; cambió la puntuación ("Hola." → "Hola,"). Whisper decide la puntuación, así que si importa el texto exacto, **no la tomes como dato fiel**. Con audio limpio y sintético los modelos chicos alcanzan; con ruido o varias voces la diferencia entre tamaños crece, y ahí conviene probar `small` o más.

Esta cadena (voz sintetizada → transcripción) es además una forma barata de **verificar que una voz es inteligible** sin escucharla.

## 7. Qué no hace
- **No separa quién habla** (eso es *diarización*): Whisper solo transcribe. Para identificar hablantes hay que usar otra herramienta, o un servicio como *ElevenLabs*.
- **No entiende el contenido**: transcribir no es resumir ni analizar. Eso lo hace un modelo de lenguaje con el texto ya transcripto.
- **No es infalible con nombres propios y términos técnicos**: "Panadería Luna" puede salir "Panadería Luna" o "panadería luna". Revisá lo que importe.

## 8. Dónde encaja en un sistema
```text
voz ─► Whisper ─► texto ─► agente (resume, extrae tareas, clasifica) ─► texto ─► Kokoro ─► voz
```
Sirve para dictar tareas al sistema, transcribir reuniones, procesar notas de voz recibidas por Telegram (*Telegram (bots)*) o subtitular. Como corre local, es adecuado para audio con datos de clientes.

## Siguiente paso
`ejemplos/transcribir/` y `practica.md`.

## Ver también
- [Transformers](../../fundamentos/transformers/README.md)
- [Alucinaciones y límites](../../fundamentos/alucinaciones-y-limites/README.md)
- [Los conceptos de Ollama](../ollama/conceptos.md)
- [Kokoro](../kokoro/README.md)
- [ElevenLabs](../elevenlabs/README.md)
- [Telegram (bots)](../../interfaces/telegram/README.md)
