# Quick start: n8n

Objetivo: tener n8n funcionando y correr tu primer flujo ("hola mundo").

## Requisitos
- Node.js (la documentación pide 20.19 a 24.x).
- Una carpeta de trabajo.

## 1. Instalar
```bash
mkdir mi-n8n && cd mi-n8n && npm init -y
npm install n8n@2
npm install-scripts approve sqlite3 isolated-vm   # solo si usás npm 12
npm rebuild sqlite3 isolated-vm
./node_modules/.bin/n8n --version
```
Si preferís probarlo sin instalar: `npx n8n`.

## 2. Arrancar
```bash
export N8N_USER_FOLDER=$PWD/datos     # dónde guarda sus datos
export NODES_EXCLUDE='[]'             # habilita el nodo Execute Command
./node_modules/.bin/n8n start
```
Abrí http://localhost:5678 en el navegador. La primera vez te pide crear una cuenta local.

## 3. Hola mundo
Sin usar la interfaz, con el flujo de ejemplo del repositorio (en otra terminal, con las mismas variables):
```bash
cd automatizacion/n8n/ejemplos/flujo-basico
n8n import:workflow --input=workflow.json
n8n execute --id=flujoBasico0001
```
Resultado esperado: tres líneas, una por item:
```text
hola mundo tiene 10 caracteres
sistemas inteligentes tiene 21 caracteres
n8n tiene 3 caracteres
```
Con la interfaz: en el editor, abrí el flujo importado y apretá **Execute workflow**; hacé clic en cada nodo para ver qué entra y qué sale.

## Si algo falla
Ver `problemas.md` (npm 12, Node, nodo Execute Command no reconocido).

## Siguiente paso
`conceptos.md`, después `ejemplos/flujo-basico/README.md` y `practica.md`.
