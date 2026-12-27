# tech-kb

Base de conocimiento personal: una carpeta por tecnología, con el detalle a fondo, links a las fuentes oficiales y ejemplos que corren.

## Convenciones
- Cada tecnología vive en `<categoría>/<tecnología>/` con `README.md`, `conceptos.md`, `referencia.md`, `problemas.md` y `ejemplos/`.
- Toda afirmación importante cita su fuente. Se marca **(doc)** si viene de la documentación oficial y **(probado)** si la verifiqué, con versión y fecha.
- Los links de los `README.md` están cargados de memoria y figuran como "consultado: pendiente" hasta que los abra y confirme.
- Para sumar una tecnología, copiar `_plantilla/` dentro de la categoría que corresponda.

## Índice

### Agentes y código
| Tecnología | Qué es | Estado |
|---|---|---|
| [Claude Code](agentes/claude-code/README.md) | Agente de programación de Anthropic para la terminal. | esqueleto |
| [opencode](agentes/opencode/README.md) | Agente de programación open source, agnóstico de proveedor de modelo. | esqueleto |
| [Skills y AGENTS.md](agentes/skills-agents-md/README.md) | Formas portables de darle instrucciones y capacidades a un agente. | esqueleto |

### Automatización
| Tecnología | Qué es | Estado |
|---|---|---|
| [n8n](automatizacion/n8n/README.md) | Plataforma de automatización de flujos con nodos, ejecutable en local. | esqueleto |
| [Formularios y chat de n8n](automatizacion/formularios-chat-n8n/README.md) | Disparadores de n8n que exponen un formulario o un chat a otra persona. | esqueleto |
| [Google Sheets (API)](automatizacion/google-sheets/README.md) | Hojas de cálculo accesibles por API, usadas como registro de datos. | esqueleto |

### Modelos e IA especializada
| Tecnología | Qué es | Estado |
|---|---|---|
| [Ollama](modelos/ollama/README.md) | Ejecuta modelos de lenguaje en local. | esqueleto |
| [API de Gemini](modelos/gemini-api/README.md) | API de modelos de Google, con nivel gratuito. | esqueleto |
| [API de Claude](modelos/claude-api/README.md) | API de modelos de Anthropic (incluye Haiku). | esqueleto |
| [ElevenLabs](modelos/elevenlabs/README.md) | Servicio de síntesis y clonación de voz. | esqueleto |
| [Whisper](modelos/whisper/README.md) | Modelo de transcripción de voz a texto, ejecutable en local. | esqueleto |
| [Kokoro](modelos/kokoro/README.md) | Modelo de síntesis de voz liviano, ejecutable en local. | esqueleto |

### Protocolos (MCP, A2A)
| Tecnología | Qué es | Estado |
|---|---|---|
| [MCP (Model Context Protocol)](protocolos/mcp/README.md) | Protocolo para que un agente use herramientas, recursos y prompts externos. | esqueleto |
| [FastMCP](protocolos/fastmcp/README.md) | Librería de Python para crear servidores MCP. | esqueleto |
| [MCP Inspector](protocolos/mcp-inspector/README.md) | Herramienta para probar y depurar servidores MCP. | esqueleto |
| [SDK de MCP en TypeScript](protocolos/mcp-typescript-sdk/README.md) | SDK oficial de MCP para TypeScript. | esqueleto |
| [MCP Apps](protocolos/mcp-apps/README.md) | Extensión de MCP para devolver interfaces interactivas. | esqueleto |
| [A2A (Agent2Agent)](protocolos/a2a/README.md) | Protocolo para que agentes de distintos proveedores colaboren entre sí. | esqueleto |
| [A2A Inspector](protocolos/a2a-inspector/README.md) | Herramienta para probar agentes A2A y sus Agent Cards. | esqueleto |

### Interfaces y canales
| Tecnología | Qué es | Estado |
|---|---|---|
| [Telegram Bot API](interfaces/telegram/README.md) | API para crear bots en Telegram. | esqueleto |
| [Slack API](interfaces/slack/README.md) | API para crear apps y bots en Slack. | esqueleto |
| [Cloudflare Tunnel](interfaces/cloudflare-tunnel/README.md) | Expone un servicio local a internet sin abrir puertos. | esqueleto |

### Conocimiento y colaboración
| Tecnología | Qué es | Estado |
|---|---|---|
| [Obsidian](conocimiento/obsidian/README.md) | Editor de notas en Markdown con enlaces entre notas. | esqueleto |
| [GitHub](conocimiento/github/README.md) | Alojamiento de repositorios Git y colaboración. | esqueleto |
