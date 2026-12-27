# Referencia de ElevenLabs

## Instalación del SDK
```bash
pip install elevenlabs python-dotenv
```

## Autenticación
Variable `ELEVENLABS_API_KEY`; en la API REST, cabecera `xi-api-key`.

## Texto a voz
`POST https://api.elevenlabs.io/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128`, cuerpo JSON con `text` y `model_id`. SDK: `client.text_to_speech.convert(text, voice_id, model_id, output_format)`.

## Voz a texto
Modelos `scribe_v3` (grabado) y `scribe_v3_live` (tiempo real, WebSocket). SDK: `client.speech_to_text.convert(model_id=..., file=...)`. Referencia: https://elevenlabs.io/docs/api-reference/speech-to-text/convert

## Servidor MCP (local, archivado)
```bash
uvx elevenlabs-mcp
```
Variables: `ELEVENLABS_API_KEY` (obligatoria), `ELEVENLABS_MCP_BASE_PATH`, `ELEVENLABS_MCP_OUTPUT_MODE` (`files`, `resources` o ambos), `ELEVENLABS_DEFAULT_VOICE_ID`. Herramientas: `text_to_speech`, `speech_to_text`, `text_to_sound_effects`, `search_voices`, `list_models`, `get_voice`, `voice_clone`, `isolate_audio`, `check_subscription`, y las de agentes conversacionales.

## Servidor MCP alojado
`https://api.elevenlabs.io/v1/mcp`, con OAuth.

## Precios y límites
Se consultan en el sitio de ElevenLabs; cambian.
