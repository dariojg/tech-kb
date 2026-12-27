# Referencia de n8n

## Instalación (npm)
Según la documentación: requiere Node.js entre 20.19 y 24.x. El paquete `n8n` en npm queda en la última versión 2.x (de la 3.0 en adelante no se publica en npm).

```bash
npx n8n                  # probar sin instalar
npm install n8n -g       # instalación global
n8n                      # arrancar (o: n8n start)
```
Se abre en http://localhost:5678. Actualizar: `npm update -g n8n`.

### Instalación local en una carpeta (la usada para probar)
```bash
mkdir mi-n8n && cd mi-n8n && npm init -y
npm install n8n@2
npm install-scripts approve sqlite3 isolated-vm   # npm 12: ver problemas.md
npm rebuild sqlite3 isolated-vm
./node_modules/.bin/n8n --version
```

## Variables de entorno usadas
| Variable | Efecto |
|---|---|
| `N8N_PORT` | Puerto (por defecto 5678). |
| `N8N_USER_FOLDER` | Carpeta de datos y base SQLite. |
| `NODES_EXCLUDE` | Nodos que no se cargan. Por defecto incluye Execute Command y Local File Trigger. Definirla reemplaza esa lista. `NODES_EXCLUDE='[]'` habilita todos. |
| `WEBHOOK_URL` | URL pública de los webhooks (con túneles). |
| `N8N_PAYLOAD_SIZE_MAX` | Tamaño máximo de payload (16 MB por defecto). |

## Comandos de línea
```bash
n8n start
n8n import:workflow --input=archivo.json
n8n list:workflow
n8n execute --id=<id>
n8n --version
```

## Salud
`GET /healthz` devuelve `{"status":"ok"}`.

## Nodo Execute Command
Parámetros: *Execute Once* y *Command*. Varios comandos: unidos con `&&` o uno por línea. Corre en el shell de la máquina; con colas, en el worker.

## Nodo Webhook
Métodos DELETE, GET, HEAD, PATCH, POST, PUT. Respuesta: inmediata, al terminar el último nodo, por nodo *Respond to Webhook*, o streaming. Autenticación: ninguna, básica, cabecera, JWT, usuario de n8n. Opciones: lista de IP permitidas, CORS, código de respuesta.

## Nodo AI Agent
Prompt tomado del nodo anterior (`chatInput`) o definido a mano. Opciones: System Message, Max Iterations (10), Return Intermediate Steps, streaming. Soporta modelos de OpenAI, Groq, Mistral, Anthropic, entre otros.

## Nodo Wait
Reanudar: tras un intervalo, a una hora, por llamada a webhook (`$execution.resumeUrl`) o por formulario. Esperas de menos de 65 segundos quedan en memoria; más largas, en la base de datos.
