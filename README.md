# tech-kb

Base de conocimiento personal: una carpeta por tecnología, con el detalle a fondo, links a las fuentes oficiales, ejemplos que corren, etc.

## Cómo se usa para estudiar
Los temas de `fundamentos/` son conceptuales: se leen con `conceptos.md` y se ven funcionando con `ejemplos/`. Cada herramienta se estudia en este orden: `quickstart.md` (instalar y hacer andar el hola mundo) → `conceptos.md` (entender) → `ejemplos/` (ver funcionando) → `practica.md` (hacerlo vos y autoevaluarte) → `referencia.md` y `problemas.md` (consulta).

## Convenciones
- Cada tecnología vive en `<categoría>/<tecnología>/` con `README.md`, `quickstart.md`, `conceptos.md`, `referencia.md`, `problemas.md`, `practica.md` y `ejemplos/`. Los temas conceptuales de `fundamentos/` no llevan `practica.md`.
- Toda afirmación importante cita su fuente oficial.
- Los links de una ficha están cargados de memoria hasta que se lea la ficha a fondo; las fichas ya profundizadas tienen sus links abiertos y leídos.
- Para sumar una tecnología, copiar `_plantilla/` dentro de la categoría que corresponda.

## Ruta de lectura
El repositorio y el manual en PDF están ordenados para leerse de corrido: cada tema se apoya en los anteriores.

1. **Fundamentos:** cómo funciona la IA generativa, de las piezas (redes neuronales, tokens, embeddings) al modelo completo, y de ahí a sus límites, las herramientas y los agentes.
2. **Modelos:** cómo se usa un modelo concreto, por API o en local, incluidas las voces.
3. **Agentes y código:** los agentes que trabajan sobre esos modelos y cómo se les dan instrucciones.
4. **Protocolos:** cómo un agente se conecta con herramientas (MCP) y con otros agentes (A2A).
5. **Automatización:** flujos que combinan todo lo anterior.
6. **Interfaces y canales:** cómo la gente llega a esos flujos (Telegram, Slack y el túnel para exponerlos).
7. **Conocimiento y colaboración:** dónde vive el conocimiento y el trabajo compartido (notas y repositorios).

## Índice

### Fundamentos (empezar acá)
| Tema | Qué es |
|---|---|
| [IA generativa](fundamentos/ia-generativa/README.md) | El mapa: qué es un modelo y qué lo hace generativo. |
| [Redes neuronales](fundamentos/redes-neuronales/README.md) | Con qué están hechos los modelos y cómo aprenden. |
| [Tokens](fundamentos/tokens/README.md) | Con qué unidades lee y escribe un modelo. |
| [Embeddings](fundamentos/embeddings/README.md) | El significado representado con números. |
| [LLM](fundamentos/llm/README.md) | Cómo funciona un modelo de lenguaje por dentro. |
| [Transformers](fundamentos/transformers/README.md) | La arquitectura y la atención en detalle. |
| [Muestreo](fundamentos/muestreo/README.md) | Cómo se elige el siguiente token. |
| [Entrenamiento](fundamentos/entrenamiento/README.md) | De dónde viene lo que sabe un modelo. |
| [Contexto](fundamentos/contexto/README.md) | Qué ve el modelo y por qué no tiene memoria. |
| [Prompting](fundamentos/prompting/README.md) | Cómo se arma un buen pedido. |
| [Alucinaciones y límites](fundamentos/alucinaciones-y-limites/README.md) | Por qué inventa y cómo se maneja. |
| [RAG](fundamentos/rag/README.md) | Darle conocimiento propio sin reentrenar. |
| [Tool use](fundamentos/tool-use/README.md) | Cómo un modelo usa herramientas. |
| [Multimodal](fundamentos/multimodal/README.md) | Imagen, audio y video. |
| [Agente y harness](fundamentos/agente-y-harness/README.md) | Qué convierte a un modelo en un agente. |
| [IA general](fundamentos/ia-general/README.md) | Hacia dónde va y qué se discute. |

Orden de estudio en [fundamentos/README.md](fundamentos/README.md).

### Modelos e IA especializada
| Tecnología | Qué es |
|---|---|
| [API de Claude](modelos/claude-api/README.md) | API de modelos de Anthropic (incluye Haiku). |
| [API de Gemini](modelos/gemini-api/README.md) | API de modelos de Google, con nivel gratuito. |
| [Ollama](modelos/ollama/README.md) | Ejecuta modelos de lenguaje en local. |
| [Whisper](modelos/whisper/README.md) | Modelo de transcripción de voz a texto, ejecutable en local. |
| [Kokoro](modelos/kokoro/README.md) | Modelo de síntesis de voz liviano, ejecutable en local. |
| [ElevenLabs](modelos/elevenlabs/README.md) | Servicio de síntesis y clonación de voz. |

### Agentes y código
| Tecnología | Qué es |
|---|---|
| [Claude Code](agentes/claude-code/README.md) | Agente de programación de Anthropic para la terminal. |
| [opencode](agentes/opencode/README.md) | Agente de programación open source, agnóstico de proveedor de modelo. |
| [Skills y AGENTS.md](agentes/skills-agents-md/README.md) | Formas portables de darle instrucciones y capacidades a un agente. |

### Protocolos (MCP, A2A)
| Tecnología | Qué es |
|---|---|
| [MCP (Model Context Protocol)](protocolos/mcp/README.md) | Protocolo para que un agente use herramientas, recursos y prompts externos. |
| [FastMCP](protocolos/fastmcp/README.md) | Librería de Python para crear servidores MCP. |
| [SDK de MCP en TypeScript](protocolos/mcp-typescript-sdk/README.md) | SDK oficial de MCP para TypeScript. |
| [MCP Inspector](protocolos/mcp-inspector/README.md) | Herramienta para probar y depurar servidores MCP. |
| [MCP Apps](protocolos/mcp-apps/README.md) | Extensión de MCP para devolver interfaces interactivas. |
| [A2A (Agent2Agent)](protocolos/a2a/README.md) | Protocolo para que agentes de distintos proveedores colaboren entre sí. |
| [A2A Inspector](protocolos/a2a-inspector/README.md) | Herramienta para probar agentes A2A y sus Agent Cards. |

### Automatización
| Tecnología | Qué es |
|---|---|
| [n8n](automatizacion/n8n/README.md) | Plataforma de automatización de flujos con nodos, ejecutable en local. |
| [Formularios y chat de n8n](automatizacion/formularios-chat-n8n/README.md) | Disparadores de n8n que exponen un formulario o un chat a otra persona. |
| [Google Sheets (API)](automatizacion/google-sheets/README.md) | Hojas de cálculo accesibles por API, usadas como registro de datos. |

### Interfaces y canales
| Tecnología | Qué es |
|---|---|
| [Cloudflare Tunnel](interfaces/cloudflare-tunnel/README.md) | Expone un servicio local a internet sin abrir puertos. |
| [Telegram Bot API](interfaces/telegram/README.md) | API para crear bots en Telegram. |
| [Slack API](interfaces/slack/README.md) | API para crear apps y bots en Slack. |

### Conocimiento y colaboración
| Tecnología | Qué es |
|---|---|
| [Obsidian](conocimiento/obsidian/README.md) | Editor de notas en Markdown con enlaces entre notas. |
| [GitHub](conocimiento/github/README.md) | Alojamiento de repositorios Git y colaboración. |
