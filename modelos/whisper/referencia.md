# Referencia de Whisper

## OpenAI Whisper
```bash
pip install -U openai-whisper          # requiere ffmpeg instalado en el sistema
whisper audio.flac audio.mp3 --model turbo
whisper japanese.wav --language Japanese
whisper japanese.wav --model medium --language Japanese --task translate
whisper --help
```
Modelo por defecto: `turbo`. Idiomas soportados: ver `whisper/tokenizer.py` en el repositorio.

## faster-whisper
```bash
pip install faster-whisper "av<19"
```
```python
from faster_whisper import WhisperModel
modelo = WhisperModel("small", device="cpu", compute_type="int8")
segmentos, info = modelo.transcribe("audio.mp3", language="es")
# info.language, info.language_probability, info.duration
# cada segmento: .start, .end, .text
```
`segmentos` es un generador: la transcripción ocurre al recorrerlo.

## Tamaños
`tiny`, `base`, `small`, `medium`, `large`, `turbo`; con `.en` para inglés en los cuatro primeros.
