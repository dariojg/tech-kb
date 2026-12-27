# Problemas conocidos de opencode

## `@opencode/cli's postinstall script was not run`
npm 12 bloquea scripts de instalación. `npm install-scripts approve @opencode/cli` y `npm rebuild @opencode/cli`.

## Documentación de otra versión
Si algo de lo que copiaste no funciona (`permission`, `bash`, `mcp` con servidores sueltos), es de la V1. En la V2: `permissions` como lista y `mcp.servers`.

## Los comandos responden con otra carpeta
Sin `--standalone`, los comandos hablan con el servicio en segundo plano. Probado: `opencode mcp list` dijo "No MCP servers configured" aun con un servidor declarado en el `opencode.json` del proyecto, y `debug config`, ejecutado con `--standalone`, sí mostró ese servidor. Para diagnosticar, usá `--standalone` y `debug config`.

## `mcp list` no muestra servidores del proyecto
En la prueba, ni siquiera con `--standalone` apareció el servidor declarado en `opencode.json` (aunque `debug config` sí lo mostraba). No se pudo determinar si `mcp list` solo muestra los agregados con `mcp add` o si es un defecto; no confíes en ese comando para verificar.

## Login de Claude
Se hace primero en Claude Code (`claude auth login`) y después `/connect`. Sin Claude Code instalado no hay forma de usar esa opción.

## Modelos gratuitos incluidos
`opencode models` lista modelos del propio servicio marcados "free". Dependen del proveedor y pueden cambiar; `OPENCODE_DISABLE_FREE_MODELS=1` los oculta.

## Gemini
La documentación solo describe `/connect` con clave de API de Google AI Studio (y un inicio de sesión de pago "AI Ultra" en piloto). No muestra variable de entorno ni snippet de configuración.
