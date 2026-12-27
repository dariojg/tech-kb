# Práctica del MCP Inspector

## Ejercicios
**1.** Corré el Inspector en modo web y conectalo al servidor de inventario por HTTP.
**2.** Listá herramientas y anotá, para cada una, qué verá el modelo (nombre, descripción, esquema).
<details><summary>Pista</summary>Todo está en la respuesta de tools/list.</details>
**3.** Llamá a cada herramienta con argumentos válidos e inválidos.
**4.** Con `--cli`, escribí un script de shell que haga `tools/call` y falle si `isError` es `true`.
<details><summary>Pista</summary>Pasá la salida por `jq -e '.isError == false'`.</details>
**5.** Conectá el Inspector por stdio a un servidor tuyo.
**6.** Provocá un problema (una herramienta con descripción vaga) y mirá cómo se ve en `tools/list`.

## Proyecto integrador
Un script `probar.sh` que levante tu servidor, ejecute cuatro llamadas con el Inspector en modo CLI, compare con valores esperados y devuelva código de salida distinto de cero si algo falla.

## Autoevaluación
- ¿Qué variable elimina el Inspector respecto de probar con un agente?
- ¿Cuándo usar `--cli` y cuándo el modo web?
- ¿Cómo se pasan argumentos a una herramienta desde la línea de comandos?
