# Quick start: Kokoro

Objetivo: convertir un texto en un archivo de audio, sin internet después de descargar el modelo.

## Requisitos
Python y `uv`. Unos 350 MB de espacio para el modelo.

## 1. Instalar y descargar el modelo
```bash
cd modelos/kokoro/ejemplos/sintetizar
uv venv .venv
uv pip install --python .venv/bin/python -r requirements.txt
curl -L -O https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/kokoro-v1.0.onnx
curl -L -O https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/voices-v1.0.bin
```

## 2. Hola mundo
```bash
.venv/bin/python sintetizar.py
```
Resultado: `frase.wav: 3.4 s a 24000 Hz`. Abrí el archivo con cualquier reproductor.

Con tu propio texto:
```bash
.venv/bin/python sintetizar.py "Buenos días, ¿cómo estás?" saludo.wav
```

## 3. Comprobar sin escuchar
Pasá `frase.wav` por Whisper (el quick start de *Whisper*): debe devolver el mismo texto.

## Siguiente paso
`conceptos.md` y `practica.md`.

## Ver también
- [El quick start de Whisper](../whisper/quickstart.md)
