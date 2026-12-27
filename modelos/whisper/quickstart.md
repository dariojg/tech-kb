# Quick start: Whisper

Objetivo: transcribir un audio a texto en tu máquina.

## Requisitos
Python y `uv` (o `pip`).

## 1. Instalar
```bash
cd modelos/whisper/ejemplos/transcribir
uv venv .venv
uv pip install --python .venv/bin/python -r requirements.txt   # faster-whisper y av<19
```
El `av<19` es necesario: con la 19.1.0 la transcripción falla (ver `problemas.md`).

## 2. Hola mundo
El repositorio incluye un audio de prueba, `frase.wav`. La primera vez descarga el modelo:
```bash
.venv/bin/python transcribir.py frase.wav tiny
```

Resultado esperado:
```text
idioma: es (probabilidad 1.00) | duracion 3.4 s
[ 0.00 ->  3.36] Hola, este es un sistema inteligente que habla en español.
```

## 3. Con tu propio audio
```bash
.venv/bin/python transcribir.py mi-audio.mp3 base
```

## Siguiente paso
`conceptos.md` y `practica.md`.
