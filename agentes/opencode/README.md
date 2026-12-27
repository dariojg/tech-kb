# opencode

Agente de programación y automatización de terminal, de código abierto y **independiente del proveedor de modelos**: se conecta a Claude, a ChatGPT, a Gemini o a un modelo local.

- **Categoría:** Agentes
- **Paquete:** `@opencode/cli` (2.6.7)
- **Sitio:** https://opencode.ai

## Fuentes oficiales
- Documentación: https://opencode.ai/docs/
- Configuración: https://opencode.ai/docs/config/
- Proveedores: https://opencode.ai/docs/providers/
- Modelos: https://opencode.ai/docs/models/
- Agentes: https://opencode.ai/docs/agents/
- Reglas (AGENTS.md): https://opencode.ai/docs/rules/
- Servidores MCP: https://opencode.ai/docs/mcp-servers/
- Permisos: https://opencode.ai/docs/permissions/
- Comandos: https://opencode.ai/docs/commands/
- CLI: https://opencode.ai/docs/cli/

## Qué es y para qué sirve
Hace lo mismo que Claude Code en lo esencial (leer y editar archivos, ejecutar comandos, usar MCP, subagentes, reglas del proyecto), pero **el modelo es intercambiable**. Es la pieza que da independencia: si una suscripción se acaba o cambian las condiciones, cambiás una línea de configuración y seguís con otro proveedor o con un modelo local de *Ollama*.

## Cuidado con la versión
El paquete `opencode-ai` de npm (1.19.6) y el paquete `@opencode/cli` (2.6.7) son generaciones distintas, con configuración diferente. Esta ficha describe la **V2**. Mucho material de internet describe la V1 (`permission`, `bash`, claves de MCP directamente bajo `mcp`).

## Orden de lectura

1. `quickstart.md` (instalar y hacer andar el hola mundo)
2. `conceptos.md`
3. `ejemplos/proyecto-con-agente/README.md`
4. `practica.md`, `referencia.md`, `problemas.md`

## Ver también
- [Ollama](../../modelos/ollama/README.md)
