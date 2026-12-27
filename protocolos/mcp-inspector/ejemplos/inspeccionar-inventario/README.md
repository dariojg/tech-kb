# Inspeccionar el servidor de inventario

## Escenario
Tenés el servidor de el ejemplo «servidor-inventario» de *FastMCP* y querés comprobar que está bien antes de dárselo a un agente.

## Pasos
```bash
# 1. servidor por HTTP
python servidor.py --http &

# 2. listar herramientas
npx @modelcontextprotocol/inspector --cli http://127.0.0.1:8765/mcp \
    --transport http --method tools/list

# 3. llamar a una herramienta
npx @modelcontextprotocol/inspector --cli http://127.0.0.1:8765/mcp \
    --transport http --method tools/call --tool-name stock --tool-arg sku=SILLA
```

## Qué se ve
El paso 2 imprime las dos herramientas con su `description` y `inputSchema`; en `stock`, por ejemplo, `sku` es obligatorio y de tipo string. El paso 3 imprime:
```json
{ "content": [{ "type": "text", "text": "12" }], "structuredContent": { "result": 12 }, "isError": false }
```

## Modo web
```bash
npx @modelcontextprotocol/inspector
```
Abre una interfaz en el navegador. Elegí el transporte, pegá la URL, conectá y probá las herramientas con formularios.

## Variaciones
- Llamá a `reponer` con `cantidad=0` y leé el error.
- Cambiá `sku=SILLA` por `sku=INEXISTENTE`.
- Probalo por stdio: en vez de la URL pasale el comando que lanza el servidor.

## Ver también
- [El ejemplo «servidor-inventario» de FastMCP](../../../fastmcp/ejemplos/servidor-inventario/README.md)
