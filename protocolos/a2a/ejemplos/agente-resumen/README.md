# Agente A2A de resumen

## Escenario
Querés que un agente le pida a *otro agente* que haga una tarea, sin conocer cómo está construido. El segundo agente publica una tarjeta que dice qué sabe hacer; el primero la lee, le manda un mensaje y recibe una tarea resuelta.

## Archivos
- `servidor.py`: el agente remoto. Cuenta palabras y devuelve la primera oración.
- `cliente.py`: descubre al agente por su tarjeta y le envía un texto.

## Requisitos
```bash
uv venv .venv
uv pip install --python .venv/bin/python "a2a-sdk[http-server]" httpx
```
Probado con `a2a-sdk` 1.4.1 y Python 3.12. **El extra `[http-server]` es necesario**: sin él, el servidor falla con `Packages starlette and sse-starlette are required`.

## Correrlo
```bash
.venv/bin/python servidor.py &
curl http://127.0.0.1:9999/.well-known/agent-card.json
.venv/bin/python cliente.py
```

## Qué pasa por dentro
1. El cliente pide `/.well-known/agent-card.json` y lee nombre, habilidades y la URL del servicio.
2. Envía un mensaje con la operación `SendMessage`.
3. El servidor ejecuta `ResumenExecutor.execute`, que publica eventos en una cola: la **tarea** nueva, el estado `WORKING`, un **artefacto** con el resultado y el estado `COMPLETED`.
4. El cliente recibe la tarea terminada, con el artefacto y el historial.

## Qué se ve
```text
agente: Agente de resumen | habilidades: ['resumen']
...
status { state: TASK_STATE_COMPLETED ... }
artifacts { name: "resumen"  parts { text: "8 palabras. Primera oracion: Hola mundo" } }
```

## El mensaje crudo
```bash
curl -s -X POST http://127.0.0.1:9999/ -H 'Content-Type: application/json' -H 'A2A-Version: 1.0' \
  -d '{"jsonrpc":"2.0","id":1,"method":"SendMessage","params":{"message":{"messageId":"m1","role":"ROLE_USER","parts":[{"text":"Hola mundo. Probando."}]}}}'
```
Respuesta (recortada): `{"result":{"task":{"id":"...","status":{"state":"TASK_STATE_COMPLETED",...},"artifacts":[{"name":"resumen","parts":[{"text":"3 palabras. Primera oracion: Hola mundo"}]}]}}}`.

Con el nombre viejo `message/send` el servidor responde `Method not found` (código -32601).

## Variaciones
- Pasá `streaming=True` en el cliente y en la tarjeta para recibir los estados a medida que ocurren.
- Cambiá el ejecutor para llamar a un modelo (por ejemplo *Ollama*).
- Hacé que el agente pida más información con `TASK_STATE_INPUT_REQUIRED`.

## Ver también
- [Ollama](../../../../modelos/ollama/README.md)
