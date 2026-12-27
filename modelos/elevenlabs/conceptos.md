# Conceptos de ElevenLabs

## 1. Local o servicio
| | Local (Kokoro + Whisper) | ElevenLabs |
|---|---|---|
| Costo por uso | ninguno | por carácter (texto a voz) y por segundo de audio (otras operaciones) |
| Privacidad | el texto y el audio no salen | salen hacia el servicio |
| Calidad y expresividad | buena, limitada | alta, con muchas voces y control |
| Funciones | texto a voz, voz a texto | además efectos de sonido, aislamiento de voz, clonación, agentes |
| Requiere | descargar modelos y hardware | una clave de API y conexión |

Los precios cambian: consultalos en el sitio. Existe un **nivel gratuito**, con límites que también cambian.

## 2. Autenticación
Una clave de API, que se guarda en una variable de entorno o un archivo `.env`, **nunca en el código**:
```bash
ELEVENLABS_API_KEY=<tu clave>
```
La API la recibe en la cabecera `xi-api-key`.

## 3. Texto a voz
Con la API REST:
```bash
curl -X POST "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128" \
  -H "xi-api-key: $ELEVENLABS_API_KEY" -H "Content-Type: application/json" \
  -d '{"text": "Hola, ¿cómo estás?", "model_id": "eleven_v4"}' --output saludo.mp3
```
Con el SDK de Python:
```python
from elevenlabs.client import ElevenLabs
elevenlabs = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))
audio = elevenlabs.text_to_speech.convert(
    text="Hola, ¿cómo estás?",
    voice_id="JBFqnCBsd6RMkjVDRZzb",
    model_id="eleven_v4",
    output_format="mp3_44100_128",
)
```
`audio` es un flujo de fragmentos que se escriben a un archivo. Se elige una **voz** (por su identificador), un **modelo** y un **formato de salida**.

## 4. Voz a texto
La documentación describe dos modelos: `scribe_v3` para audio grabado y `scribe_v3_live` para tiempo real por WebSocket. Frente a Whisper aporta:
- marcas de tiempo por palabra,
- **identificación de hablantes** (hasta 32),
- detección de eventos de audio (risas, aplausos),
- archivos de hasta 5 GB y 15 horas.

La salida es un JSON con `language_code`, `text` y una lista `words`, cada palabra con `text`, `start`, `end`, `type` y `speaker_id`.

## 5. Como MCP puente
El servidor MCP de ElevenLabs expone sus funciones como herramientas: `text_to_speech`, `speech_to_text`, `text_to_sound_effects`, `search_voices`, `voice_clone`, `isolate_audio`, entre otras. Así un agente genera audio sin que vos escribas la integración.

Configuración local de ejemplo (de su README):
```json
{ "mcpServers": { "ElevenLabs": {
    "command": "uvx", "args": ["elevenlabs-mcp"],
    "env": { "ELEVENLABS_API_KEY": "<tu clave>" } } } }
```
**Importante:** ese repositorio está **archivado y marcado como deprecado**; su README remite a un servidor alojado por ElevenLabs en `https://api.elevenlabs.io/v1/mcp`, que usa OAuth y no requiere clave local. Es un ejemplo de algo que importa en tu diseño: **un MCP puente depende de un tercero y puede dejar de mantenerse**. Por eso conviene tener un plan B (`modelos/kokoro/` para la voz).

## 6. Cuidados
- La clave es un secreto con costo asociado: no la subas a un repositorio.
- Todo texto que sintetices o audio que transcribas viaja al servicio: revisá la política antes de usar datos de terceros.
- Clonar una voz exige el consentimiento de la persona.
- Poné un límite de gasto antes de automatizar.

## Siguiente paso
`ejemplos/voz-con-api/`.
