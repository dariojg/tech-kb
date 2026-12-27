# Quick start: ElevenLabs

Objetivo: generar un archivo de voz con la API.

## Requisitos
- Una cuenta de ElevenLabs y una clave de API (hay un nivel gratuito con límites; consultalos en el sitio).
- Python y `uv`.

## 1. Instalar
```bash
cd modelos/elevenlabs/ejemplos/voz-con-api
uv venv .venv
uv pip install --python .venv/bin/python elevenlabs
export ELEVENLABS_API_KEY=...        # tu clave; nunca en el código
```

## 2. Hola mundo
```bash
.venv/bin/python hablar.py "Buenos días, esta es mi voz de prueba." prueba.mp3
```
Resultado: un archivo `prueba.mp3`. Cada ejecución consume de tu cuota.

## 3. Sin el script, con `curl`
```bash
curl -X POST "https://api.elevenlabs.io/v1/text-to-speech/JBFqnCBsd6RMkjVDRZzb?output_format=mp3_44100_128" \
  -H "xi-api-key: $ELEVENLABS_API_KEY" -H "Content-Type: application/json" \
  -d '{"text": "Hola, ¿cómo estás?", "model_id": "eleven_v4"}' --output saludo.mp3
```

## Siguiente paso
`conceptos.md`.
