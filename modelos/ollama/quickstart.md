# Quick start: Ollama

Objetivo: tener un modelo local respondiendo.

## Requisitos
Una computadora con memoria suficiente para un modelo chico (varios GB libres).

## 1. Instalar (Linux)
```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama -v
```
En otros sistemas, descargá el instalador desde https://ollama.com/download.

## 2. Descargar un modelo
```bash
ollama pull llama3.2
ollama ls
```

## 3. Hola mundo
En la terminal:
```bash
ollama run llama3.2 "Deci hola en una palabra"
```
Por HTTP (el servidor escucha en `localhost:11434`):
```bash
curl http://localhost:11434/api/chat -d '{
  "model": "llama3.2",
  "messages": [{"role": "user", "content": "Deci hola en una palabra"}],
  "stream": false
}'
```
La respuesta trae `message.content` con el texto.

## 4. Mirar qué está cargado
```bash
ollama ps
```
Muestra el modelo en memoria, su tamaño y el contexto en uso.

## Siguiente paso
`conceptos.md` y `ejemplos/api-python/`.
