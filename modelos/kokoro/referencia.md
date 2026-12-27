# Referencia de Kokoro

## Con `kokoro-onnx`
```bash
pip install -U kokoro-onnx soundfile
```
Archivos del modelo (release `model-files-v1.1`): `kokoro-v1.0.onnx` y `voices-v1.0.bin`. El README menciona también una versión cuantizada, más chica.
```python
from kokoro_onnx import Kokoro
kokoro = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
muestras, frecuencia = kokoro.create("texto", voice="ef_dora", speed=1.0, lang="es")
```
El parámetro `lang` usa códigos como `en-us` o `es`.

## Con el paquete `kokoro` (PyTorch)
```python
from kokoro import KPipeline
pipeline = KPipeline(lang_code='e')            # 'e' = español
for i, (gs, ps, audio) in enumerate(pipeline(texto, voice='ef_dora')):
    sf.write(f'{i}.wav', audio, 24000)
```
Requiere `espeak-ng` instalado en el sistema.

## Códigos de idioma del paquete
`a` EE. UU., `b` Reino Unido, `e` español, `f` francés, `h` hindi, `i` italiano, `j` japonés, `p` portugués de Brasil, `z` chino mandarín.

## Frecuencia de muestreo
24000 Hz.
