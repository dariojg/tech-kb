# Conceptos del MCP Inspector

## 1. El problema que resuelve
Escribiste un servidor MCP con una herramienta `stock`. Lo conectaste a un agente, le preguntaste "¿cuántas sillas hay?" y contestó cualquier cosa. ¿De quién es la culpa? ¿Del servidor (devuelve mal), de la descripción de la herramienta (el modelo no entendió cuándo usarla), del modelo (decidió mal), o de la conexión? Con el agente de por medio es imposible saberlo: **el modelo decide si llama la herramienta, con qué argumentos y cómo interpreta el resultado**, y eso agrega una variable difícil de controlar.

El MCP Inspector es un **cliente MCP manual**: hace las mismas llamadas que haría el agente, pero con argumentos que escribís vos, y te muestra la respuesta cruda.

```text
Con agente:     modelo ──► decide ──► cliente MCP ──► servidor
Con Inspector:  vos    ───────────► Inspector     ──► servidor
```
Con eso aislás el problema: si el servidor falla ahí, el problema es del servidor; si anda ahí y falla con el agente, el problema es **cómo el agente lo usa** (casi siempre, la descripción de la herramienta).

## 2. Cómo funciona por dentro
El Inspector hace el mismo diálogo que cualquier cliente MCP (ver *MCP (Model Context Protocol)*, sección 5):
```text
Inspector ──initialize──────────────► servidor      (acuerdan versión y capacidades)
Inspector ──notifications/initialized►
Inspector ──tools/list──────────────► servidor      (¿qué herramientas hay?)
Inspector ──tools/call {stock, sku}─► servidor      (usala con esto)
Inspector ◄──resultado───────────────
```
Lo único distinto es que cada paso lo disparás vos, desde una interfaz o desde la línea de comandos, y ves el JSON completo de ida y de vuelta.

### Tres modos
```bash
npx @modelcontextprotocol/inspector            # web (por defecto)
npx @modelcontextprotocol/inspector --cli ...  # un comando, una respuesta
npx @modelcontextprotocol/inspector --tui ...  # interfaz de terminal
```
El modo `--cli` imprime JSON, así que sirve para **scripts y pruebas automáticas**: podés verificar tu servidor sin abrir ninguna ventana.

### Indicarle el servidor
- Por **URL** (HTTP): `--cli http://127.0.0.1:8765/mcp --transport http`
- Por **comando** (stdio): el Inspector lanza el servidor como subproceso y pasa los argumentos.

## 3. Un recorrido típico: qué se prueba, en orden
1. **tools/list:** ¿aparece la herramienta con el nombre, la descripción y el esquema esperados? **Esto es exactamente lo que verá el modelo.** Si la descripción es vaga ("hace cosas con productos"), ya encontraste por qué el agente se confunde: leela como si fueras el modelo, sin ver el código.
2. **tools/call con argumentos válidos:** ¿devuelve lo correcto?
3. **tools/call con argumentos inválidos** (una cantidad negativa, un campo faltante): ¿el error es claro? Un buen servidor dice qué estuvo mal; uno malo se cae o devuelve basura. El modelo necesita un error entendible para corregirse.
4. **resources/read** y **prompts/get**, si el servidor ofrece recursos y prompts.
5. Recién ahí, conectarlo al agente.

## 4. Leer el resultado
En la prueba hecha con el servidor de inventario, `tools/call` de `stock` devolvió:
```json
{ "content": [ { "type": "text", "text": "12" } ],
  "structuredContent": { "result": 12 }, "isError": false }
```
Los tres campos que importan:
- `isError`: ¿falló la ejecución de la herramienta? (Distinto de un error del protocolo.)
- `content`: lo que **ve el modelo**.
- `structuredContent`: el dato tipado, para programas.

Además ves cosas que normalmente no mirás, como el `outputSchema` que FastMCP generó automáticamente y la descripción que tendrá que leer el modelo.

## 5. Tipos de argumento
`--tool-arg clave=valor`: si la propiedad del esquema es `string`, el texto se deja tal cual; para otros tipos, el valor se interpreta como JSON (`cantidad=5` llega como número, no como texto). Si un argumento llega con el tipo equivocado, es lo primero que hay que revisar.

## 6. Un hábito
Antes de conectar un servidor nuevo a Claude Code, opencode o n8n, hacé `tools/list` y `tools/call` con el Inspector. Si ahí falla, no pierdas tiempo mirando al agente. Es lo mismo que probar una función antes de usarla dentro de un programa grande.

## Siguiente paso
`ejemplos/inspeccionar-inventario/` y `practica.md`.

## Ver también
- [MCP (Model Context Protocol)](../mcp/README.md)
