"""Texto a voz con la API de ElevenLabs. Necesita ELEVENLABS_API_KEY en el entorno."""
import os
import sys

from elevenlabs.client import ElevenLabs

clave = os.getenv("ELEVENLABS_API_KEY")
if not clave:
    sys.exit("Falta ELEVENLABS_API_KEY (exportala o ponela en un .env, nunca en el codigo)")

texto = sys.argv[1] if len(sys.argv) > 1 else "Hola, este es un sistema inteligente."
salida = sys.argv[2] if len(sys.argv) > 2 else "voz.mp3"

cliente = ElevenLabs(api_key=clave)
audio = cliente.text_to_speech.convert(
    text=texto,
    voice_id="JBFqnCBsd6RMkjVDRZzb",
    model_id="eleven_v4",
    output_format="mp3_44100_128",
)
with open(salida, "wb") as f:
    for fragmento in audio:
        f.write(fragmento)
print(f"guardado en {salida}")
