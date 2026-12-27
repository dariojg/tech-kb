# Práctica de opencode

## Ejercicios
**1.** Instalá `@opencode/cli`. Si npm bloquea el postinstall, aprobalo y reconstruí.
**2.** Corré `opencode --version` y `opencode debug paths`. Anotá dónde guarda configuración, datos y logs.
**3.** Conectá un proveedor con `/connect` y elegí un modelo con `/models`.
**4.** Conectá Ollama sin configuración extra: `ollama serve`, un modelo descargado, y mirá `/models`.
<details><summary>Pista</summary>Ver `modelos/ollama/`.</details>
**5.** Copiá `ejemplos/proyecto-con-agente/` y verificá con `debug config` y `debug agents`.
**6.** Escribí una regla de permisos que permita `npm test` pero deniegue `rm`. Probá el orden: ¿qué pasa si invertís las reglas?
<details><summary>Pista</summary>La última que coincide gana.</details>
**7.** Creá un agente propio que solo pueda leer y otro que solo pueda escribir en una carpeta.
**8.** Agregá tu servidor MCP de `protocolos/fastmcp/` y comprobá cómo se llaman sus herramientas.
**9.** Ejecutá `opencode run` con dos modelos distintos sobre la misma consigna y compará.

## Proyecto integrador
Un proyecto de tu problema propio con `AGENTS.md`, dos agentes (uno de lectura y otro de ejecución acotada), un comando y un MCP propio, que funcione con un modelo local y con uno de nube cambiando una sola línea.

## Autoevaluación
- ¿Qué formato tiene el identificador de un modelo?
- ¿Qué regla de permisos gana si dos coinciden?
- ¿Por qué un comando puede responder con datos de otra carpeta?
- ¿Qué diferencia hay entre `opencode-ai` y `@opencode/cli`?
- ¿Cómo se comparte `AGENTS.md` con Claude Code?
