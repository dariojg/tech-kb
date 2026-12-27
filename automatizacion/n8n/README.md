# n8n

Plataforma de automatización de flujos: conectás **nodos** en un lienzo, y cada nodo recibe datos, hace algo y pasa el resultado al siguiente. Se puede ejecutar en tu propia máquina.

- **Categoría:** Automatización
- **Código:** https://github.com/n8n-io/n8n

## Fuentes oficiales
- Documentación: https://docs.n8n.io
- Instalación con npm: https://docs.n8n.io/hosting/installation/npm/
- Estructura de datos entre nodos: https://docs.n8n.io/data/data-structure/
- Nodo Execute Command: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.executecommand/
- Nodo Webhook: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/
- Nodo Wait: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/
- Nodo AI Agent: https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.agent/
- Aprobación humana en herramientas: https://docs.n8n.io/advanced-ai/human-in-the-loop-tools/
- MCP Client Tool: https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.toolmcp/
- MCP Server Trigger: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-langchain.mcptrigger/

## Qué es y para qué sirve
Resuelve el problema de "cada vez que pasa X, hay que hacer Y, Z y W a mano". Un **flujo** (workflow) describe esa secuencia: algo lo dispara (un horario, un mensaje, un formulario, una llamada web), los datos viajan de nodo en nodo y cada nodo hace una tarea (llamar a una API, transformar datos, escribir una hoja, consultar un modelo de IA).

Para sistemas con IA tiene tres usos centrales:
- **Orquestar:** decidir cuándo corre cada paso y con qué datos.
- **Poner una persona en el medio:** pausar un flujo hasta que alguien apruebe.
- **Conectar agentes y herramientas:** un nodo agente que usa herramientas, y servidores MCP que exponen flujos como herramientas.

## Alternativas y cuándo conviene cada una
- **Zapier / Make:** servicios en la nube, más simples, pagos y sin ejecución local.
- **Scripts propios (Python, Node):** control total, pero hay que programar y mantener todo.
- **n8n:** punto medio: visual, se puede ejecutar local y permite código puntual en un nodo.

## Orden de lectura

1. `quickstart.md` (instalar y hacer andar el hola mundo)
2. `conceptos.md`: el modelo mental, con un flujo real.
3. `ejemplos/flujo-basico/README.md`: importar y ejecutar un flujo paso a paso.
4. `practica.md`: ejercicios.
5. `referencia.md`: instalación y comandos.
6. `problemas.md`: trampas encontradas al instalar y ejecutar.
