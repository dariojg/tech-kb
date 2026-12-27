# Problemas conocidos de A2A

## `Packages starlette and sse-starlette are required`
Falta el extra: `pip install "a2a-sdk[http-server]"`.

## `Method not found` con `message/send`
Es el nombre de la 0.3. En 1.0 se usa `SendMessage`.

## La URL de la tarjeta no está donde se espera
En 1.0, la URL va dentro de cada elemento de `supportedInterfaces`.

## Tutoriales de versiones distintas
Hay mucho material de la 0.3 en circulación. Antes de copiar código, comprobá versión del protocolo y del SDK.

## Streaming sin declararlo
Si la tarjeta dice `streaming: false`, no pidas transmisión.

## Cancelar
Si tu ejecutor no implementa `cancel`, cancelar falla. El ejemplo lo deja sin soporte a propósito.

## Estado en memoria
`InMemoryTaskStore` pierde las tareas al reiniciar.
