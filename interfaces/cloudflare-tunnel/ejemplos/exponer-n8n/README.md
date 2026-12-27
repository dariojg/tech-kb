# Exponer un webhook de n8n

## Escenario
Querés que un servicio externo (por ejemplo un bot de Telegram) llame a un webhook de tu n8n local.

## Instalar cloudflared
```bash
curl -L -o cloudflared https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64
chmod +x cloudflared
./cloudflared --version
```
Resultado en la prueba: `cloudflared version 2026.12.2 (built 2026-12-17-17:19 UTC)`. En Linux, la documentación ofrece también el repositorio de paquetes de Cloudflare (https://pkg.cloudflare.com/) y los paquetes `.deb` y `.rpm`.

## Ver qué puede hacer
```bash
./cloudflared tunnel --help
```
Lista los comandos `login`, `create`, `route`, `run`, `list`, `info`, `delete`, `cleanup`, `token`, `diag` y las banderas `--url`, `--hello-world` y `--metrics`.

## Probar que el programa funciona sin publicar nada
```bash
./cloudflared tunnel --hello-world --help
```
(la bandera `--hello-world` corre un servidor de prueba propio del programa).

## Pasos para exponer n8n (túnel con nombre)
```bash
cloudflared tunnel login
cloudflared tunnel create mi-n8n
cloudflared tunnel route dns mi-n8n n8n.tu-dominio.com
cloudflared tunnel run --url http://localhost:5678 mi-n8n
```
Después arrancá n8n con la dirección pública:
```bash
WEBHOOK_URL=https://n8n.tu-dominio.com/ n8n start
```
Estos pasos requieren una cuenta y un dominio en Cloudflare; no se ejecutaron en la prueba porque abren un servicio público.

## Antes de dejarlo corriendo
1. ¿Qué rutas quedan públicas? Solo los webhooks que necesitás.
2. ¿Tiene autenticación el webhook (secreto, firma)?
3. ¿Qué nodos podría activar alguien que lo alcance?
4. ¿Cuándo lo vas a apagar?

## Variaciones
- Hacé que el flujo valide la cabecera `X-Telegram-Bot-Api-Secret-Token` (ver `../../../telegram/`).
- Probá la comprobación de salud: `cloudflared tunnel ready`.
