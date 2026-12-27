# Ollama

Programa para descargar y ejecutar modelos de lenguaje en tu propia máquina, con una interfaz de línea de comandos y una API HTTP local.

- **Categoría:** Modelos
- **Código:** https://github.com/ollama/ollama

## Fuentes oficiales
- Documentación: https://docs.ollama.com/
- Linux: https://docs.ollama.com/linux
- CLI: https://docs.ollama.com/cli
- API (generate, chat, embed, tags): https://docs.ollama.com/api/chat
- Compatibilidad con OpenAI: https://docs.ollama.com/api/openai-compatibility
- Modelfile: https://docs.ollama.com/modelfile
- Longitud de contexto: https://docs.ollama.com/context-length
- Salidas estructuradas: https://docs.ollama.com/capabilities/structured-outputs
- Llamado a herramientas: https://docs.ollama.com/capabilities/tool-calling
- GPU: https://docs.ollama.com/gpu
- Preguntas frecuentes: https://docs.ollama.com/faq

## Qué es y para qué sirve
Resuelve tres problemas de usar un modelo propio: conseguirlo, ejecutarlo y llamarlo desde otros programas. `ollama pull` lo baja, `ollama run` lo ejecuta, y mientras corre hay un servidor en `http://localhost:11434` al que cualquier programa (un flujo de n8n, un script) le habla por HTTP.

Para sistemas con IA sirve para tareas simples sin pagar por llamada, sin enviar datos afuera y sin conexión.

## Alternativas
- **API de un proveedor (Claude, Gemini):** más capaz, paga o con límites, los datos salen de tu máquina.
- **llama.cpp directo:** más control, más trabajo.
- **Ollama:** el camino corto para tener un modelo local con API.

## Orden de lectura

1. `quickstart.md` (instalar y hacer andar el hola mundo)
2. `conceptos.md`
3. `ejemplos/api-python/README.md`
4. `practica.md`
5. `referencia.md` y `problemas.md`
