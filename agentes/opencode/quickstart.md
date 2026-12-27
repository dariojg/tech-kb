# Quick start: opencode

Objetivo: instalar opencode y verificar la configuración de un proyecto.

## Requisitos
Node.js y npm (o el instalador de script).

## 1. Instalar
```bash
npm install -g @opencode/cli
```
Con npm 12, el `postinstall` queda bloqueado: `npm install-scripts approve @opencode/cli` y `npm rebuild @opencode/cli`.

## 2. Hola mundo: ver cómo lee un proyecto
```bash
cd agentes/opencode/ejemplos/proyecto-con-agente
opencode --standalone debug config
opencode --standalone debug agents
```
`debug config` muestra la configuración ya resuelta (el modelo, los permisos); `debug agents` lista, entre los incluidos, el agente `revisor` definido en el proyecto.

## 3. Conectar un modelo y usarlo
```bash
opencode
```
Dentro de la interfaz: `/connect` para elegir un proveedor, `/models` para elegir un modelo, y escribí una consigna. Con Ollama local (el quick start de *Ollama*) se detecta solo.

Sin interfaz: `opencode run "Explicá este repositorio"`.

## Siguiente paso
`conceptos.md`.

## Ver también
- [El quick start de Ollama](../../modelos/ollama/quickstart.md)
