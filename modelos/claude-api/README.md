# API de Claude

Interfaz programática para usar los modelos de Anthropic desde tus propios programas, flujos y agentes.

- **Categoría:** Modelos (servicio)
- **SDK de Python:** paquete `anthropic` (2.25.0 en las pruebas)

## Fuentes oficiales
- Visión general de la API: https://platform.claude.com/docs/en/api/overview
- Mensajes: https://platform.claude.com/docs/en/api/messages
- Uso de herramientas: https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
- Caché de prompts: https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- Conteo de tokens: https://platform.claude.com/docs/en/build-with-claude/token-counting
- Modelos: https://platform.claude.com/docs/en/about-claude/models/overview
- Límites de uso: https://platform.claude.com/docs/en/api/rate-limits
- Salidas estructuradas: https://platform.claude.com/docs/en/build-with-claude/structured-outputs
- Precios: https://platform.claude.com/docs/en/about-claude/pricing

## Qué es y para qué sirve
Es lo que está debajo de cualquier agente: una llamada HTTP que recibe mensajes y devuelve la respuesta del modelo. Usarla directamente te da control sobre el modelo, el contexto, las herramientas y el **costo**.

**No es lo mismo que la suscripción.** La suscripción a Claude (y a Claude Code) y la API son productos distintos, con facturación distinta. Un flujo de n8n que llama a la API consume crédito de API aunque tengas suscripción. Ver los problemas conocidos de *Claude Code*.

## Orden de lectura

1. `quickstart.md` (instalar y hacer andar el hola mundo)
2. `conceptos.md`
3. `ejemplos/bucle-de-herramientas/README.md`
4. `practica.md`, `referencia.md`, `problemas.md`

## Ver también
- [Los problemas conocidos de Claude Code](../../agentes/claude-code/problemas.md)
