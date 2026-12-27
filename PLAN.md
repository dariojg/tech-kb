# Plan para completar el repo

Cada tecnología sigue el mismo molde que `agentes/claude-code/` y que los temas de `fundamentos/`:

1. **README.md:** qué es, fuentes oficiales y orden de estudio.
2. **conceptos.md:** explicación desde el problema que resuelve, con analogías y snippets.
3. **ejemplos/:** escenario, funcionamiento paso a paso, variaciones. Se prueban localmente cuando la herramienta se puede instalar.
4. **practica.md:** ejercicios en orden, proyecto integrador y autoevaluación (solo en herramientas; los temas conceptuales de `fundamentos/` no la llevan).
5. **referencia.md** y **problemas.md:** instalación, comandos, trampas.

Cada tecnología se lee primero en su documentación oficial, y se publica con un commit y un push propios.

## Orden de trabajo

### Protocolos y automatización (la columna de la materia)
1. **automatizacion/n8n:** qué es un flujo (disparador, nodos, datos que viajan), instalación local con Node, credenciales, nodo AI Agent, nodo Execute Command, nodos de aprobación. Ejemplo: un flujo exportado y su explicación.
2. **modelos/ollama:** qué es correr un modelo en local, instalación, `ollama run`, modelos y cuantización, API HTTP local, uso desde n8n. Ejemplo: llamadas con `curl` y Python.
3. **protocolos/mcp:** el problema que resuelve, arquitectura cliente-servidor, los tres tipos de capacidades (herramientas, recursos, prompts), transportes (stdio y HTTP), ciclo de vida, seguridad.
4. **protocolos/fastmcp:** crear un servidor MCP en Python, herramientas, recursos y prompts con decoradores, modo HTTP. Ejemplo probado con un cliente real.
5. **protocolos/mcp-inspector:** probar y depurar un servidor sin agente de por medio. Ejemplo contra el servidor del paso anterior.
6. **protocolos/mcp-typescript-sdk:** el mismo servidor en TypeScript, como alternativa a FastMCP. Ejemplo probado con Node.
7. **protocolos/mcp-apps:** devolver interfaces interactivas desde un servidor MCP.
8. **protocolos/a2a:** agente con agente frente a agente con herramienta, Agent Card, tareas y mensajes, descubrimiento.
9. **protocolos/a2a-inspector:** probar un agente A2A y su Agent Card.

### Agentes
10. **agentes/opencode:** agente de terminal abierto y agnóstico del modelo, configuración de proveedores, uso con modelos gratuitos o locales, comparación con Claude Code.
11. **agentes/skills-agents-md:** formato portable de instrucciones y capacidades, cómo se cargan, cómo escribir buenas descripciones, cómo compartirlas entre herramientas.

### Modelos
12. **modelos/claude-api:** estructura de una llamada, mensajes y roles, uso de herramientas, caché de prompts, conteo de tokens, límites y costos, elección de modelo.
13. **modelos/gemini-api:** estructura de una llamada, nivel gratuito y sus límites, uso como modelo de reemplazo, diferencias con la API de Claude.
14. **modelos/whisper:** transcripción de voz a texto, tamaños de modelo, uso local, calidad en español, salida con marcas de tiempo.
15. **modelos/kokoro:** síntesis de voz local, voces disponibles, uso desde Python.
16. **modelos/elevenlabs:** voz como servicio, nivel gratuito, uso de la API, comparación con la opción local, envoltura como MCP puente.

### Automatización: piezas
17. **automatizacion/formularios-chat-n8n:** disparadores que exponen un formulario o un chat a otra persona.
18. **automatizacion/google-sheets:** leer y escribir hojas desde un flujo, autenticación, uso como registro de evaluaciones.

### Interfaces y canales
19. **interfaces/telegram:** crear un bot, token, mensajes entrantes y salientes, uso desde n8n.
20. **interfaces/slack:** crear una app, permisos, eventos y mensajes, uso desde n8n.
21. **interfaces/cloudflare-tunnel:** exponer un servicio local a internet sin abrir puertos, túnel temporal, seguridad.

### Conocimiento y colaboración
22. **conocimiento/obsidian:** notas en Markdown enlazadas, estructura de una base de conocimiento personal, uso como fuente para un agente.
23. **conocimiento/github:** repositorios, ramas, pull requests, uso como biblioteca compartida, Actions básico, acceso por SSH.

## Criterios de trabajo
- Las afirmaciones técnicas salen de la documentación oficial leída, no de memoria.
- Los ejemplos que se pueden instalar se ejecutan antes de publicarlos. Los que no se pueden probar acá se escriben desde la documentación y se dejan claramente como adaptados de ella.
- No se agregan precios, versiones ni límites que cambian seguido sin indicar dónde consultarlos.
- Los commits van solo con la autoría del dueño del repo.
