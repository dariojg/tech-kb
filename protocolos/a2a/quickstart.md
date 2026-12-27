# Quick start: A2A

Objetivo: levantar un agente A2A y hablarle desde un cliente.

## Requisitos
Python y `uv`.

## 1. Instalar
```bash
cd protocolos/a2a/ejemplos/agente-resumen
uv venv .venv
uv pip install --python .venv/bin/python "a2a-sdk[http-server]" httpx
```
El extra `[http-server]` es necesario: sin él el servidor no arranca.

## 2. Hola mundo
```bash
.venv/bin/python servidor.py &
curl http://127.0.0.1:9999/.well-known/agent-card.json
.venv/bin/python cliente.py
```
El `curl` muestra la **tarjeta** del agente; el cliente lee la tarjeta, envía un mensaje y recibe la tarea completada con su artefacto.

## 3. Apagar el agente
```bash
ss -ltnp | grep ':9999'     # buscá el PID y hacé kill <PID>
```

## Siguiente paso
`conceptos.md` y el quick start de *A2A Inspector* para mirar el tráfico.

## Ver también
- [El quick start de A2A Inspector](../a2a-inspector/quickstart.md)
