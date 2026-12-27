"""Sintetiza una frase en espanol con Kokoro (ONNX) y la guarda como WAV."""
import sys

import soundfile as sf
from kokoro_onnx import Kokoro

texto = sys.argv[1] if len(sys.argv) > 1 else "Hola. Este es un sistema inteligente que habla en español."
salida = sys.argv[2] if len(sys.argv) > 2 else "frase.wav"

kokoro = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
muestras, frecuencia = kokoro.create(texto, voice="ef_dora", speed=1.0, lang="es")
sf.write(salida, muestras, frecuencia)
print(f"{salida}: {len(muestras) / frecuencia:.1f} s a {frecuencia} Hz")
