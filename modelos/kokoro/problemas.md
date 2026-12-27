# Problemas conocidos de Kokoro

## Falta el modelo
`kokoro-v1.0.onnx` y `voices-v1.0.bin` deben estar donde corrés el script (o pasá la ruta).

## Pronunciación rara de números y siglas
Escribilos como se leen ("veinte" en vez de "20").

## Audio entrecortado o de baja calidad en textos largos
Las voces rinden mejor con unos 100-200 tokens. Dividí por oraciones.

## Español menos pulido que el inglés
La documentación advierte que el soporte fuera del inglés es más limitado.

## Licencias mixtas
Pesos Apache 2.0; `espeak-ng` y `phonemizer` GPL 3.0.

## Peso del modelo
Más de 300 MB; no lo subas al repositorio.
