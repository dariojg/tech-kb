# Problemas conocidos del MCP Inspector

## Los indicadores de modo van primero
`--cli` debe aparecer antes del resto de las opciones; el resto se reenvía sin cambios.

## URL sin `--transport`
Para servidores HTTP indicá `--transport http`.

## Primera ejecución lenta
`npx` descarga el paquete. Las siguientes son más rápidas.

## El servidor stdio no responde
Si imprime a stdout cosas que no son mensajes MCP, el Inspector no puede leerlo. Logs a stderr.

## Catálogo escribible
Sin `--config`, el Inspector usa `~/.mcp-inspector/mcp.json` como catálogo; si ves servidores que no recordás, vienen de ahí.
