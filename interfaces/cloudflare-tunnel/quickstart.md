# Quick start: Cloudflare Tunnel

Objetivo: instalar `cloudflared` y conocer sus comandos. Publicar un servicio requiere una cuenta y un dominio.

## 1. Instalar
```bash
curl -L -o cloudflared https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64
chmod +x cloudflared
./cloudflared --version
```

## 2. Hola mundo: ver qué sabe hacer
```bash
./cloudflared tunnel --help
```
Lista `login`, `create`, `route`, `run`, `list`, `info`, `delete`, entre otros, y la bandera `--url` (servicio local; por defecto `http://localhost:8080`).

## 3. Publicar un servicio (con cuenta y dominio)
```bash
./cloudflared tunnel login
./cloudflared tunnel create mi-tunel
./cloudflared tunnel route dns mi-tunel app.tu-dominio.com
./cloudflared tunnel run --url http://localhost:5678 mi-tunel
```
**Esto publica tu servicio en internet.** Antes de hacerlo, leé la sección de seguridad de `conceptos.md`. Para detenerlo, cortá el proceso.

## Siguiente paso
`conceptos.md` y `ejemplos/exponer-n8n/README.md`.
