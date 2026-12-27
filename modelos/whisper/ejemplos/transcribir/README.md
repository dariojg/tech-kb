# Transcribir audio con faster-whisper

## Escenario
Tenés una nota de voz y querés el texto, con los tiempos de cada tramo, sin mandar el audio a ningún servicio.

## Archivos
- `transcribir.py`: carga el modelo, transcribe y muestra los segmentos.
- `frase.wav`: audio de prueba (3,4 s) generado con Kokoro: "Hola. Este es un sistema inteligente que habla en español."
- `requirements.txt`: `faster-whisper` y `av<19`.

## Requisitos
```bash
uv venv .venv
uv pip install --python .venv/bin/python -r requirements.txt
```
**Importante:** el pin `av<19` es necesario. Con `av` 19.1.0 la transcripción falla con `TypeError: open() got an unexpected keyword argument 'metadata_errors'` (se probó con `faster-whisper` 1.2.1; funcionó con `av` 18.1.1).

La primera ejecución descarga el modelo desde Hugging Face.

## Correrlo
```bash
.venv/bin/python transcribir.py frase.wav tiny
.venv/bin/python transcribir.py frase.wav base
```

## Qué se ve
```text
idioma: es (probabilidad 1.00) | duracion 3.4 s
[ 0.00 ->  3.36] Hola, este es un sistema inteligente que habla en español.
```
Con `base` el tramo termina en 3,30 s. El texto es el mismo.

## Variaciones
- Probá `small` y comparalos con una grabación tuya con ruido.
- Quitá `language="es"` y mirá si lo detecta.
- Guardá la salida como subtítulos (`.srt`) usando `start` y `end`.
- Cambiá `compute_type` a `float32` y comparalos en tiempo.
