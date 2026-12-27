# Problemas conocidos de apps de Slack

## `not_in_channel` / `missing_scope` / `channel_not_found`
El bot no está en el canal, falta un alcance (y hay que reinstalar la app), o el identificador es incorrecto. Slack contesta 200 igual: mirá `ok`.

## La firma nunca coincide
Estás usando el cuerpo ya decodificado en vez del crudo, o un secreto equivocado, o el reloj de tu máquina está desfasado más de cinco minutos.

## Slack reintenta y duplica respuestas
Tu receptor tardó más de tres segundos. Respondé 200 antes de procesar y deduplicá por el identificador del evento.

## Slack desactiva las suscripciones
Más del 95 % de los intentos fallaron durante una hora.

## Un solo webhook por app
En n8n, alternar entre URL de prueba y producción requiere editarla en Slack.

## Rotación de tokens
Caduca a las 12 horas y rompe n8n. No se puede desactivar una vez activada.

## La URL del desafío falla
Tu receptor debe devolver el valor de `challenge` tal cual, en texto.

## Sin URL pública
Usá Socket Mode, o un túnel (*Cloudflare Tunnel*).

## Ver también
- [Cloudflare Tunnel](../cloudflare-tunnel/README.md)
