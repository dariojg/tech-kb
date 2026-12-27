# Referencia del MCP Inspector

## Ejecutar
```bash
npx @modelcontextprotocol/inspector                # web
npx @modelcontextprotocol/inspector --cli [opciones] <url o comando>
npx @modelcontextprotocol/inspector --tui
npx @modelcontextprotocol/inspector --version
```
Los indicadores de modo (`--web`, `--cli`, `--tui`) van antes de las demás opciones. Para cambiar el puerto del modo web: `mcp-inspector --web --help` explica `CLIENT_PORT`.

## Opciones del modo CLI
| Opción | Uso |
|---|---|
| `--transport http` | Transporte para una URL. |
| `--method` | Método a invocar (`tools/list`, `tools/call`, `resources/read`, ...). |
| `--tool-name` | Herramienta para `tools/call`. |
| `--tool-arg k=v` | Argumento; se repite o admite varios. Los no-string se interpretan como JSON. |
| `--uri` | URI para `resources/read`. |
| `-e K=V` | Variables de entorno para el servidor lanzado. |
| `--config`, `--server` | Leer servidores de un archivo de configuración. |
| `--catalog` | Archivo de catálogo escribible (por defecto `~/.mcp-inspector/mcp.json`). |

Lista completa: `npx @modelcontextprotocol/inspector --cli --help`.
