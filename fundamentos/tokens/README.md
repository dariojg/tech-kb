# Tokens y tokenización

Qué es un token, cómo se construye el vocabulario de un modelo y por qué eso afecta costo, límites, idioma y hasta errores curiosos como no saber contar letras.

- **Categoría:** Fundamentos
- **Requisitos previos:** *Redes neuronales*

## Fuentes
- Sennrich et al., *Neural Machine Translation of Rare Words with Subword Units* (BPE): https://arxiv.org/abs/1508.07909
- tiktoken (tokenizador de OpenAI): https://github.com/openai/tiktoken
- SentencePiece: https://github.com/google/sentencepiece
- Contador de tokens y documentación de cada proveedor: ver la doc de la API que uses.

## Cómo estudiar este tema
1. `conceptos.md`.
2. `ejemplos/bpe_juguete.py` (`python3 ejemplos/bpe_juguete.py`).
3. `referencia.md` (medir tokens) y `problemas.md` (trampas).

## Ver también
- [LLM](../llm/README.md)
