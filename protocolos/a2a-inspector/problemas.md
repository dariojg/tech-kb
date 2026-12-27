# Problemas conocidos del A2A Inspector

## `certificate signed by unknown authority`
El agente usa una CA interna. Pasá `--ca-file`.

## Agente en la máquina anfitriona desde Docker
Dentro del contenedor, `localhost` es el contenedor. Usá `host.docker.internal` (en Linux, agregá `--add-host host.docker.internal:host-gateway`).

## 401 al abrir la interfaz
Falta el token: usá la URL completa que imprimió el programa.

## Notificaciones push de agentes en otras máquinas
Necesitan `--webhook-url` o un túnel (ver el tema *Cloudflare Tunnel*).

## Versión alfa
La versión disponible es una `alpha`: puede haber cambios entre versiones.

## Ver también
- [Cloudflare Tunnel](../../interfaces/cloudflare-tunnel/README.md)
