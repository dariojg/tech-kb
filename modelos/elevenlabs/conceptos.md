# Conceptos de ElevenLabs

## 1. El problema que resuelve
Necesitás una voz con mucha naturalidad y expresividad, en varios idiomas, o transcripciones con identificación de quién habla, o la voz de una persona real con su permiso (por ejemplo, la de un cliente para su propio producto). Un modelo local chico como Kokoro (*Kokoro*) o Whisper (*Whisper*) no llega a eso. ElevenLabs es un **servicio de pago en la nube** especializado en audio: le enviás texto y devuelve voz; le enviás voz y devuelve texto.

La decisión de diseño es la de siempre en esta materia: **calidad y comodidad a cambio de enviar tus datos a un tercero y pagar por uso**. Un sistema bien diseñado decide *por tarea* cuál usar.

## 2. Local o servicio: cómo decidir

| | Local (Kokoro + Whisper) | ElevenLabs |
|---|---|---|
| Costo por uso | ninguno | por carácter (texto a voz) y por segundo de audio (otras operaciones) |
| Privacidad | el texto y el audio no salen | salen hacia el servicio |
| Calidad y expresividad | buena, limitada | alta, con muchas voces y control |
| Funciones | texto a voz, voz a texto | además efectos de sonido, aislamiento de voz, clonación, agentes |
| Requiere | descargar modelos y hardware | una clave de API y conexión |

Los precios cambian: consultalos en el sitio. Existe un **nivel gratuito**, con límites que también cambian.

Reglas de decisión prácticas:
- ¿El audio o el texto tiene datos de terceros o confidenciales? → **local**.
- ¿Hay mucho volumen de audio simple (avisos, lecturas)? → **local**, para no pagar por cada uno.
- ¿Es una pieza final donde la voz importa (una locución, un producto de cara al público)? → **servicio**.
- ¿Necesitás separar hablantes o clonar una voz? → **servicio**.

## 3. Cómo funciona por dentro
```text
Tu programa ──HTTPS POST (texto + voz + modelo + clave)──► servidores de ElevenLabs
                                                               │ generan el audio
Tu programa ◄──────────── bytes de audio (mp3, por ejemplo) ───┘
```
1. Tu programa envía una petición HTTP con el **texto**, el identificador de la **voz**, el **modelo** y el **formato** de salida. La clave va en una cabecera, nunca dentro del texto del programa.
2. El servicio procesa en sus servidores (no usás tu máquina) y devuelve los bytes del audio.
3. Tu programa los guarda en un archivo. Se factura según lo que consumas.

Es la misma estructura que cualquier API de modelo (ver *API de Claude*): una llamada sin memoria, con la clave en una cabecera y el costo por uso.

## 4. Autenticación
Una clave de API, que se guarda en una variable de entorno o un archivo `.env`, **nunca en el código**:
```bash
ELEVENLABS_API_KEY=<tu clave>
```
La API la recibe en la cabecera `xi-api-key`. La clave está asociada a tu gasto: si se filtra, otra persona consume tu crédito.

## 5. Texto a voz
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
Tres decisiones en cada llamada: la **voz** (por su identificador, que sacás de la biblioteca de voces), el **modelo** (cambian de generación y de costo) y el **formato de salida** (códec, frecuencia y tasa de bits). `audio` es un flujo de fragmentos que se escriben a un archivo.

## 6. Voz a texto
La documentación describe dos modelos: `scribe_v3` para audio grabado y `scribe_v3_live` para tiempo real por WebSocket. Frente a Whisper (*Whisper*) aporta:
- marcas de tiempo por palabra,
- **identificación de hablantes** (hasta 32): clave en reuniones y entrevistas,
- detección de eventos de audio (risas, aplausos),
- archivos de hasta 5 GB y 15 horas.

La salida es un JSON con `language_code`, `text` y una lista `words`, cada palabra con `text`, `start`, `end`, `type` y `speaker_id`.

## 7. ElevenLabs como MCP puente
El servidor MCP de ElevenLabs expone sus funciones como herramientas: `text_to_speech`, `speech_to_text`, `text_to_sound_effects`, `search_voices`, `voice_clone`, `isolate_audio`, entre otras. Así un agente genera audio sin que vos escribas la integración (ver *MCP (Model Context Protocol)*).

Configuración local de ejemplo (de su README):
```json
{ "mcpServers": { "ElevenLabs": {
    "command": "uvx", "args": ["elevenlabs-mcp"],
    "env": { "ELEVENLABS_API_KEY": "<tu clave>" } } } }
```
**Importante:** ese repositorio está **archivado y marcado como deprecado**; su README remite a un servidor alojado por ElevenLabs en `https://api.elevenlabs.io/v1/mcp`, que usa OAuth y no requiere clave local. Es un ejemplo de algo que importa en tu diseño: **un MCP puente depende de un tercero y puede dejar de mantenerse**. Por eso conviene tener un plan B (*Kokoro* para la voz).

## 8. Cuidados
- La clave es un secreto con costo asociado: no la subas a un repositorio.
- Todo texto que sintetices o audio que transcribas **viaja al servicio**: revisá su política antes de usar datos de terceros.
- **Clonar una voz exige el consentimiento de la persona.** Es un límite ético y, según el caso, legal.
- Poné un **límite de gasto** antes de automatizar: un flujo que genera audio sin tope es un riesgo de costo.

## Siguiente paso
`ejemplos/voz-con-api/`.

## Ver también
- [Kokoro](../kokoro/README.md)
- [Whisper](../whisper/README.md)
- [API de Claude](../claude-api/README.md)
- [MCP (Model Context Protocol)](../../protocolos/mcp/README.md)
