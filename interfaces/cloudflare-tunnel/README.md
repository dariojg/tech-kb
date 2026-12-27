# Cloudflare Tunnel

Servicio de Cloudflare que publica un servicio de tu máquina en internet **sin abrir puertos** ni tener una dirección IP pública: un programa, `cloudflared`, abre una conexión saliente hacia Cloudflare y el tráfico entra por ahí.

- **Categoría:** Interfaces
- **Programa:** `cloudflared` (2026.12.2 en las pruebas)

## Fuentes oficiales
- Visión general de Tunnel: https://developers.cloudflare.com/tunnel/
- Descargas de cloudflared: https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/downloads/
- Conector Cloudflare Tunnel: https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/
- Repositorio: https://github.com/cloudflare/cloudflared

## Qué es y para qué sirve
Tu n8n local no es alcanzable desde afuera. Si querés que Telegram, Slack o un formulario público lleguen a él, necesitás una dirección pública. El túnel la da sin tocar el router.

## Orden de lectura

1. `quickstart.md` (instalar y hacer andar el hola mundo)
2. `conceptos.md`
3. `ejemplos/exponer-n8n/README.md`
4. `practica.md`, `referencia.md`, `problemas.md`
