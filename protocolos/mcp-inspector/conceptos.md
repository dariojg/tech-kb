# Conceptos del MCP Inspector

## 0. El escenario
Escribiste un servidor MCP con una herramienta `stock`. Lo conectaste a un agente, le preguntaste "¿cuántas sillas hay?" y contestó cualquier cosa. ¿Es culpa del servidor, de la descripción de la herramienta, del modelo o de la conexión? Con el agente de por medio no se puede saber: el modelo decide si llama la herramienta, con qué argumentos, y cómo interpreta el resultado.

El MCP Inspector es un **cliente MCP manual**: te deja hacer vos las mismas llamadas que haría el agente, con los argumentos que vos elijas, y ver la respuesta cruda. Si el servidor falla ahí, el problema es del servidor; si anda ahí y falla con el agente, el problema es cómo el agente lo usa (casi siempre, la descripción).

## 0.1 Cómo funciona por dentro
El Inspector hace el mismo baile que cualquier cliente MCP (ver `../mcp/`):
```text
Inspector ──initialize──────────────► servidor      (acuerdan versión y capacidades)
Inspector ──notifications/initialized►
Inspector ──tools/list──────────────► servidor      (¿qué herramientas hay?)
Inspector ──tools/call {stock, sku}─► servidor      (usala con esto)
Inspector ◄──resultado───────────────
```
Lo único distinto es que cada paso lo disparás vos desde una interfaz (o desde la línea de comandos) y ves el JSON completo de ida y de vuelta.

## 0.2 Un recorrido típico
1. Levantás el servidor del ejemplo y le apuntás el Inspector.
2. **Listás las herramientas.** Ves exactamente lo que vería el modelo: nombre, descripción, esquema de argumentos. Si la descripción es vaga ("hace cosas con productos"), ya encontraste por qué el agente se confunde.
3. **Llamás una herramienta con argumentos válidos** y ves el resultado crudo: contenido, dato estructurado y si hubo error.
4. **La llamás mal a propósito** (una cantidad negativa, un campo faltante) y mirás cómo responde: un buen servidor devuelve un error claro, uno malo se cae o devuelve basura.
5. Recién ahí lo conectás al agente.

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
