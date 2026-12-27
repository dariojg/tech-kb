# Quick start: SDK de TypeScript para MCP

Objetivo: un servidor MCP en TypeScript y un cliente que lo llame.

## Requisitos
Node.js 20 o superior.

## 1. Usar el ejemplo del repositorio
```bash
cd protocolos/mcp-typescript-sdk/ejemplos/servidor-inventario-ts
npm install
```

## 2. Hola mundo
```bash
npx tsx src/cliente.ts
```
El cliente lanza el servidor por stdio, lista las herramientas y las llama. Salida:
```text
herramientas: [ 'stock', 'reponer' ]
stock SILLA: [ { type: 'text', text: '12' } ]
reponer: [ { type: 'text', text: 'MESA: 8' } ]
cantidad=0 -> isError: true [{"type":"text","text":"Input validation error: ...
```

## 3. Empezar un proyecto propio
```bash
mkdir mi-servidor && cd mi-servidor && npm init -y
npm pkg set type=module
npm install @modelcontextprotocol/server @modelcontextprotocol/client zod
npm install -D tsx typescript
```
Y partí de `src/servidor.ts` del ejemplo.

## Siguiente paso
`conceptos.md`.
