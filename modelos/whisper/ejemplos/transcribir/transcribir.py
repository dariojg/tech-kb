"""Transcribe un audio con faster-whisper y muestra los segmentos con tiempos."""
import sys

from faster_whisper import WhisperModel

audio = sys.argv[1] if len(sys.argv) > 1 else "frase.wav"
tamano = sys.argv[2] if len(sys.argv) > 2 else "tiny"

# int8 en CPU: corre en cualquier maquina, a costa de algo de precision
modelo = WhisperModel(tamano, device="cpu", compute_type="int8")
segmentos, info = modelo.transcribe(audio, language="es")
print(f"idioma: {info.language} (probabilidad {info.language_probability:.2f}) | duracion {info.duration:.1f} s")
for s in segmentos:
    print(f"[{s.start:5.2f} -> {s.end:5.2f}] {s.text.strip()}")
