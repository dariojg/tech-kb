# Problemas conocidos de Whisper

## `open() got an unexpected keyword argument 'metadata_errors'`
`faster-whisper` 1.2.1 con `av` 19.1.0. Solución probada: `av<19` (funcionó con 18.1.1). Si `av<15` intenta compilar y falla, usá solo versiones con rueda: `uv pip install --only-binary av "av<19"`.

## `ffmpeg` no encontrado
Solo con el Whisper original. faster-whisper no lo necesita.

## Texto inventado en silencios
Whisper alucina con audio vacío o ruido. Filtrá el silencio antes o revisá el resultado.

## Puntuación distinta a la esperada
Es parte de la generación. Comparar texto exacto exige normalizar.

## Descarga inicial
La primera vez baja el modelo; sin conexión falla. Después queda en la caché local.

## Lento en CPU
Probá un tamaño menor o `compute_type="int8"`.

## `turbo` no traduce
Para traducir al inglés usá `medium` o `large`.
