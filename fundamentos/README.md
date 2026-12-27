# Fundamentos

La base de todo lo demás: cómo funciona la IA generativa antes de hablar de agentes o herramientas. Se estudia en este orden, y está pensado para que cada tema se apoye en los anteriores: primero las piezas (red neuronal, tokens, embeddings), después el modelo que las junta (LLM, transformer, muestreo), después cómo aprende y qué ve (entrenamiento, contexto, prompting), después sus límites y cómo se compensan (alucinaciones, RAG, herramientas), y al final multimodal, agentes y el debate sobre hacia dónde va.

| # | Tema | Pregunta que responde |
|---|---|---|
| 1 | [IA generativa](ia-generativa/README.md) | ¿Qué es y dónde encaja cada cosa? |
| 2 | [Redes neuronales](redes-neuronales/README.md) | ¿Con qué están hechos los modelos y cómo aprenden? |
| 3 | [Tokens](tokens/README.md) | ¿Con qué unidades lee y escribe? |
| 4 | [Embeddings](embeddings/README.md) | ¿Cómo se representa el significado con números? |
| 5 | [LLM](llm/README.md) | ¿Cómo funciona un modelo de lenguaje por dentro? |
| 6 | [Transformers](transformers/README.md) | ¿Cómo es la arquitectura y cómo funciona la atención? |
| 7 | [Muestreo](muestreo/README.md) | ¿Cómo elige el siguiente token? (temperatura) |
| 8 | [Entrenamiento](entrenamiento/README.md) | ¿De dónde viene lo que sabe? |
| 9 | [Contexto](contexto/README.md) | ¿Qué ve el modelo y por qué no tiene memoria? |
| 10 | [Prompting](prompting/README.md) | ¿Cómo se arma un buen pedido? |
| 11 | [Alucinaciones y límites](alucinaciones-y-limites/README.md) | ¿Por qué inventa y cómo se maneja? |
| 12 | [RAG](rag/README.md) | ¿Cómo darle conocimiento propio? |
| 13 | [Tool use](tool-use/README.md) | ¿Cómo usa herramientas? |
| 14 | [Multimodal](multimodal/README.md) | ¿Y las imágenes, el audio y el video? |
| 15 | [Agente y harness](agente-y-harness/README.md) | ¿Qué convierte a un modelo en un agente? |
| 16 | [IA general](ia-general/README.md) | ¿Hacia dónde va, y qué se discute? |

Cada tema tiene `conceptos.md` (la explicación) y, donde corresponde, `ejemplos/` ejecutables y `problemas.md`. Son temas conceptuales: no llevan ejercicios.

Después de Fundamentos siguen las categorías de herramientas: `../agentes/`, `../automatizacion/`, `../modelos/`, `../protocolos/`.
