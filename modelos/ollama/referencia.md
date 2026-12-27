# Referencia de Ollama

## Instalación (Linux)
```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama -v
```
Manual: descargar el tar de https://ollama.com/download y ejecutar `ollama serve`. Servicio systemd recomendado con `ExecStart=/usr/bin/ollama serve`. Logs: `journalctl -e -u ollama`. Actualizar: volver a correr el instalador.

## CLI
| Comando | Qué hace |
|---|---|
| `ollama run <modelo> ["prompt"]` | Sesión interactiva o una respuesta. |
| `ollama pull <modelo>` | Descargar. |
| `ollama ls` | Listar modelos. |
| `ollama ps` | Modelos cargados, procesador y contexto. |
| `ollama rm <modelo>` | Borrar. |
| `ollama stop <modelo>` | Descargar de memoria. |
| `ollama serve` | Iniciar el servidor. |
| `ollama create <nombre> -f Modelfile` | Crear variante. |
| `ollama cp <origen> <destino>` | Copiar con otro nombre. |
| `ollama show --modelfile <modelo>` | Ver su Modelfile. |

## API (base `http://localhost:11434`)
| Método y ruta | Uso |
|---|---|
| `POST /api/generate` | Prompt suelto. |
| `POST /api/chat` | Mensajes con roles, `tools`, `format`. |
| `POST /api/embed` | `input` texto o lista; devuelve `embeddings`. |
| `GET /api/tags` | Modelos instalados. |
| `POST /v1/chat/completions` | Formato OpenAI. |

Campos comunes: `model`, `stream` (por defecto `true`), `format` (`"json"` o esquema), `options`, `keep_alive`. Las duraciones de la respuesta están en nanosegundos.

## Modelfile
Instrucciones: `FROM` (obligatoria), `PARAMETER`, `TEMPLATE`, `SYSTEM`, `MESSAGE`, `LICENSE`. `FROM` acepta nombre, directorio Safetensors o archivo GGUF.

## Variables de entorno
`OLLAMA_HOST`, `OLLAMA_MODELS`, `OLLAMA_CONTEXT_LENGTH`, `OLLAMA_KEEP_ALIVE`, `OLLAMA_ORIGINS`, `OLLAMA_NUM_PARALLEL`, `OLLAMA_MAX_LOADED_MODELS`, `OLLAMA_MAX_QUEUE`, `OLLAMA_FLASH_ATTENTION`, `OLLAMA_KV_CACHE_TYPE`. La lista completa: `ollama serve --help`.

## Dónde guarda los modelos
Linux (servicio): `/usr/share/ollama/.ollama/models`. Cambiar con `OLLAMA_MODELS`.

## GPU
NVIDIA con compute capability 5.0 o superior y driver reciente; AMD con ROCm en Linux; Apple con Metal. Detalle en https://docs.ollama.com/gpu.
