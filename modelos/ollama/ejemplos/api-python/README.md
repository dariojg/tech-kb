# Cliente Python para la API de Ollama

## Escenario
Querés usar un modelo local desde un script: preguntar algo y, sobre todo, recibir **datos con forma fija** que otro programa pueda leer.

## Archivos
- `cliente.py`: funciones `chat`, `json_estructurado`, `embeddings`, con solo la biblioteca estándar.
- `servidor_falso.py`: imita tres respuestas de Ollama para practicar sin tener el programa instalado.

## Cómo funciona
1. `chat` arma `{"model", "messages", "stream": false}` y lee `message.content` de la respuesta.
2. `json_estructurado` agrega `format` con un esquema; el modelo responde con un JSON que cumple el esquema y se lee con `json.loads`.
3. `embeddings` llama a `/api/embed` con una lista de textos y devuelve un vector por texto.

## Con Ollama real
```bash
ollama pull llama3.2
python3 cliente.py llama3.2
```

## Sin Ollama (simulador)
```bash
python3 servidor_falso.py &
python3 cliente.py
```
Salida con el simulador:
```text
modelos: ['llama3.2:latest']
Hola
{'pais': 'Argentina', 'capital': 'Buenos Aires'}
```
Con el simulador solo se comprueba que las peticiones están bien armadas; las respuestas son fijas. El comportamiento real del modelo hay que verlo con Ollama.

## Variaciones
- Poné `"stream": true` y leé línea por línea para ver el NDJSON.
- Agregá `num_ctx` en `options` y compará con `ollama ps`.
- Apuntá el cliente a `/v1/chat/completions` con el formato de OpenAI.
