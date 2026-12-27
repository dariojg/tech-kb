# Referencia de Cloudflare Tunnel

## Instalación (Linux)
Binario: `cloudflared-linux-amd64` desde https://github.com/cloudflare/cloudflared/releases/latest, o paquetes `.deb`/`.rpm`, o el repositorio https://pkg.cloudflare.com/. Imagen Docker: `cloudflare/cloudflared`. En macOS, `brew install cloudflared`. Cloudflare soporta versiones de hasta un año de antigüedad.

## Versión
```bash
cloudflared --version
cloudflared version
```

## Comandos de `cloudflared tunnel`
| Comando | Uso |
|---|---|
| `login` | Autenticarse con Cloudflare. |
| `create <nombre>` | Crear un túnel. |
| `route` | Asociar un nombre de dominio al túnel. |
| `run` | Poner en marcha el túnel. |
| `list`, `info`, `delete`, `cleanup` | Administración. |
| `token` | Obtener las credenciales de un túnel existente. |
| `ready` | Comprobar el punto `/ready` (código de salida). |
| `diag` | Informe de diagnóstico. |

## Banderas
`--url <URL>` (servicio local; por defecto `http://localhost:8080`), `--hello-world`, `--no-autoupdate`, `--metrics`, `--loglevel`.

## Con n8n
`WEBHOOK_URL=https://<tu-dominio>/` y, con un proxy delante, `N8N_PROXY_HOPS=1`.
