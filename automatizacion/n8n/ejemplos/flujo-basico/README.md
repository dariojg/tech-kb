# Flujo básico: items, campo calculado y comando

## Escenario
Tenés una lista de textos y querés saber cuántos caracteres tiene cada uno, y dejar escrito un mensaje por cada texto. Es lo mínimo para ver cómo viajan los items.

## Cómo está armado

```text
Inicio manual ──► Crear items ──► Calcular largo ──► Ejecutar comando
```

1. **Inicio manual** (Manual Trigger): arranca el flujo a mano.
2. **Crear items** (Code): devuelve tres items con un campo `texto`.
3. **Calcular largo** (Edit Fields): agrega el campo `largo` con la expresión `{{ $json.texto.length }}` y conserva el resto de campos.
4. **Ejecutar comando** (Execute Command): corre `echo "{{ $json.texto }} tiene {{ $json.largo }} caracteres"` una vez por item.

## Requisitos
- Node.js 20.19 a 24.x según la documentación. **Se probó con Node 26 y funcionó**, ver los problemas conocidos de *n8n*.
- n8n instalado (ver la referencia de *n8n*).
- El nodo Execute Command habilitado con `NODES_EXCLUDE='[]'`.

## Cómo correrlo

```bash
export N8N_USER_FOLDER=$PWD/datos-n8n
export NODES_EXCLUDE='[]'

n8n import:workflow --input=workflow.json
n8n execute --id=flujoBasico0001
```

## Qué se ve
Entre otras cosas, la ejecución imprime el resultado de cada item del último nodo, con estado `success`:

```text
"exitCode": 0,  "stdout": "hola mundo tiene 10 caracteres"
"exitCode": 0,  "stdout": "sistemas inteligentes tiene 21 caracteres"
"exitCode": 0,  "stdout": "n8n tiene 3 caracteres"
```

Tres items entran al último nodo, tres comandos corren.

## Qué pasa si no habilitás el nodo
Sin `NODES_EXCLUDE='[]'`, la ejecución falla con `Unrecognized node type: n8n-nodes-base.executeCommand`.

## Variaciones
- En el nodo **Ejecutar comando** activá "Execute Once": corre una sola vez con el primer item.
- Cambiá `texto.length` por `texto.toUpperCase()` y renombrá el campo.
- Agregá un nodo Webhook como disparador y llamalo con `curl`.

## Abrirlo en la interfaz
`n8n start` y abrí http://localhost:5678. Importá `workflow.json` desde el menú del lienzo.

## Ver también
- [Los problemas conocidos de n8n](../../problemas.md)
- [La referencia de n8n](../../referencia.md)
