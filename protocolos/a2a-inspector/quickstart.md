# Quick start: A2A Inspector

Objetivo: abrir un agente A2A en el Inspector y ver su tarjeta y su tráfico.

## Requisitos
- Go (para instalarlo) o el binario de la página de releases.
- Un agente A2A funcionando (el quick start de *A2A (Agent2Agent)*, en el puerto 9999).

## 1. Instalar
```bash
go install github.com/a2aproject/a2a-inspector@v1.0.0-alpha.2
```
El binario queda en `$(go env GOPATH)/bin`.

## 2. Hola mundo
```bash
a2a-inspector -a localhost:9999
```
Escucha en `127.0.0.1:8080`, imprime una URL con un token de sesión y abre el navegador. Ahí:
1. Mirá la **tarjeta** y su validación.
2. Mandá un mensaje desde el chat.
3. Abrí la pestaña de **tráfico** para ver la petición real.

## Siguiente paso
`conceptos.md`.

## Ver también
- [El quick start de A2A (Agent2Agent)](../a2a/quickstart.md)
