# Conceptos del MCP Inspector

## 1. Separar "servidor" de "agente"
Un agente agrega una variable difícil de controlar: el modelo. El Inspector la elimina. Hace lo mismo que cualquier cliente (initialize, tools/list, tools/call) pero con argumentos escritos por vos.

```text
Con agente:     modelo ──► decide ──► cliente MCP ──► servidor
Con Inspector:  vos    ───────────► Inspector     ──► servidor
```

## 2. Tres modos
```bash
npx @modelcontextprotocol/inspector            # web (por defecto)
npx @modelcontextprotocol/inspector --cli ...  # un comando, una respuesta
npx @modelcontextprotocol/inspector --tui ...  # interfaz de terminal
```
El modo `--cli` sirve para scripts y para pruebas automáticas: imprime JSON.

## 3. Indicarle el servidor
- Por **URL** (HTTP): `--cli http://127.0.0.1:8765/mcp --transport http`
- Por **comando** (stdio): el Inspector lo lanza y pasa los argumentos al servidor.

## 4. Qué se prueba, en orden
1. **tools/list:** ¿aparece la herramienta con el nombre, la descripción y el esquema esperados? Esto es lo que verá el modelo.
2. **tools/call:** ¿con argumentos válidos devuelve lo correcto?
3. **Argumentos inválidos:** ¿el error es claro?
4. **resources/read** y **prompts/get** si el servidor los tiene.

## 5. Leer el resultado
En la prueba hecha con el servidor de inventario, `tools/call` de `stock` devolvió:
```json
{ "content": [ { "type": "text", "text": "12" } ],
  "structuredContent": { "result": 12 }, "isError": false }
```
Lo que importa: `isError` (¿falló la ejecución?), `content` (lo que ve el modelo) y `structuredContent` (el dato tipado).

También se ve cosas que normalmente no mirás: el `outputSchema` que FastMCP generó automáticamente y la descripción que tendrá que leer el modelo.

## 6. Tipos de argumento
`--tool-arg clave=valor`: si la propiedad del esquema es `string`, se deja el texto tal cual; para otros tipos, el valor se interpreta como JSON (`cantidad=5` llega como número).

## 7. Un hábito útil
Antes de conectar un servidor nuevo a Claude Code o n8n, hacé `tools/list` y `tools/call` con el Inspector. Si ahí falla, no pierdas tiempo mirando al agente.

## Siguiente paso
`ejemplos/inspeccionar-inventario/` y `practica.md`.
