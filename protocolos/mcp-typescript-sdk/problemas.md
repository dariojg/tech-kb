# Problemas conocidos del SDK de TypeScript

## Dos versiones de Node en la documentación
Una guía pide Node 20 o superior, el tutorial del sitio pide 24. Con Node 26 funcionó.

## Scripts de instalación bloqueados (npm 12)
`npm install` avisa que `esbuild` quedó con su script bloqueado. En las pruebas, `tsx` funcionó igual; si dejara de hacerlo, `npm install-scripts approve esbuild`.

## `console.log` rompe un servidor stdio
Usá `console.error`.

## Cliente y servidor de épocas distintas
La versión `2026-07-28` del protocolo cambia el handshake; la documentación indica que `serveStdio` negocia ambos. `server.connect(new StdioServerTransport())` atiende solo clientes del estilo anterior.

## Sin estado entre pedidos por HTTP
Como la fábrica se ejecuta en cada pedido, una variable creada adentro se pierde.

## `type: module`
Sin eso, los `import` fallan: el SDK solo publica módulos ES.
