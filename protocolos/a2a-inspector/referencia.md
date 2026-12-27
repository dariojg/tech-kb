# Referencia del A2A Inspector

## Instalación
```bash
go install github.com/a2aproject/a2a-inspector@v1.0.0-alpha.2     # requiere Go reciente
docker run --rm -p 127.0.0.1:8080:8080 ghcr.io/a2aproject/a2a-inspector
```
Hay binarios para Linux, macOS y Windows en la página de releases; verificalos con `checksums.txt`.

## Banderas principales
| Bandera | Uso |
|---|---|
| `-a`, `--agent-card` | Tarjeta a abrir (host o URL completa). |
| `-e`, `--endpoint` | Interfaz sin tarjeta (requiere `--transport`). |
| `--transport` | `rest`, `jsonrpc` o `grpc`. |
| `--a2a-version` | `1.0` o `0.3`. |
| `--auth` | Atajo para la cabecera `Authorization`. |
| `--svc-param k=v` | Parámetro de servicio enviado al agente. |
| `--port`, `--host` | Dónde escucha (por defecto `127.0.0.1:8080`). |
| `--no-open` | No abrir el navegador. |
| `--webhook-url` | URL base para notificaciones push (por ejemplo un túnel). |
| `--ca-file` | CA propia para agentes con certificado interno. |

Para servicios compartidos: `--hosted` y sus límites. Lista completa: `a2a-inspector --help`.

## Variables
`GOOGLE_API_KEY` o `GEMINI_API_KEY` activan el agente anfitrión. `A2A_INSPECTOR_CA_FILE` equivale a `--ca-file`.
