# Texto a voz con la API de ElevenLabs

## Escenario
Querés que tu sistema responda con una voz de mayor calidad que la local, para una pieza que se va a mostrar a otras personas.

## Archivos
- `hablar.py`: convierte un texto en un MP3.

## Requisitos
```bash
uv venv .venv
uv pip install --python .venv/bin/python elevenlabs
export ELEVENLABS_API_KEY=...        # desde tu cuenta de ElevenLabs
```
Sin la variable, el script se detiene con un mensaje claro y no llama a ninguna API.

## Correrlo
```bash
.venv/bin/python hablar.py "Buenos días, esta es mi voz de prueba." prueba.mp3
```
Resultado: un archivo `prueba.mp3`. Cada ejecución consume de tu cuota (texto a voz se cobra por carácter).

## Cómo funciona
1. Lee la clave del entorno.
2. `text_to_speech.convert` envía el texto con una voz, un modelo y un formato.
3. La respuesta llega en fragmentos que se escriben al archivo.

El identificador de voz y el modelo vienen de los ejemplos de la documentación: revisá en tu cuenta qué voces y modelos tenés disponibles.

## Comparar con la opción local
```bash
# local
python ../../../kokoro/ejemplos/sintetizar/sintetizar.py "Buenos días, esta es mi voz de prueba." local.wav
```
Escuchá ambos y anotá diferencias de naturalidad, acento y costo.

## Variaciones
- Probá otras voces y modelos.
- Usá el MCP de ElevenLabs desde Claude Code o opencode en vez del script.
- Agregá voz a texto con `speech_to_text.convert` y compará con Whisper.
