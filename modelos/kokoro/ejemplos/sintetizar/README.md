# Sintetizar una frase en español

## Escenario
Querés que tu sistema responda con voz, sin servicios externos.

## Archivos
- `sintetizar.py`: genera un WAV con la voz `ef_dora`.
- `requirements.txt`: `kokoro-onnx` y `soundfile`.

## Requisitos
```bash
uv venv .venv
uv pip install --python .venv/bin/python -r requirements.txt
curl -L -O https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/kokoro-v1.0.onnx
curl -L -O https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/voices-v1.0.bin
```
Los dos archivos van junto al script (no se incluyen en el repositorio: pesan más de 300 MB).

## Correrlo
```bash
.venv/bin/python sintetizar.py
.venv/bin/python sintetizar.py "Buenos días, ¿cómo estás?" saludo.wav
```
Salida de la primera: `frase.wav: 3.4 s a 24000 Hz`.

## Verificarlo sin escuchar
Pasá el WAV por el ejemplo «transcribir» de *Whisper*: debería volver el mismo texto.

## Variaciones
- Probá `em_alex` o `em_santa` y escuchá la diferencia.
- Cambiá `speed` a 0,8 y a 1,2.
- Partí un texto largo en oraciones y concatená los audios.

## Ver también
- [El ejemplo «transcribir» de Whisper](../../../whisper/ejemplos/transcribir/README.md)
