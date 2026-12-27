# Problemas conocidos de Cloudflare Tunnel

## n8n muestra URL con `localhost`
Falta `WEBHOOK_URL`.

## El webhook deja de funcionar tras reiniciar
La dirección pública cambió, o el túnel no está corriendo. Con un túnel con nombre, la dirección es estable.

## Se expone más de lo previsto
El túnel publica todo el servicio. Limitá qué rutas llegan y no dejes el editor accesible.

## `cloudflared` se actualiza solo
Puede reiniciarse al actualizar; `--no-autoupdate` lo evita.

## La protección de Cloudflare "no alcanza"
Una URL pública llega hasta tu servicio: validá secretos y firmas en el flujo.

## Políticas de la red
Algunas redes de organizaciones restringen conexiones salientes de este tipo.

## Versión muy vieja
Cloudflare soporta versiones de hasta un año: actualizá.
