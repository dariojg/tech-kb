# Embeddings: el significado como números

Cómo se convierte texto (o imágenes) en vectores donde **cercanía significa parecido de significado**. Es la base de la búsqueda semántica, de RAG y de cómo el modelo representa cada token por dentro.

- **Categoría:** Fundamentos
- **Requisitos previos:** *Redes neuronales*, *Tokens y tokenización*

## Fuentes
- Mikolov et al., *Efficient Estimation of Word Representations in Vector Space* (word2vec): https://arxiv.org/abs/1301.3781
- Reimers y Gurevych, *Sentence-BERT*: https://arxiv.org/abs/1908.10084
- FAISS (búsqueda de vectores): https://github.com/facebookresearch/faiss
- pgvector (vectores en PostgreSQL): https://github.com/pgvector/pgvector
- Documentación de embeddings de cada proveedor (los modelos y dimensiones cambian).

## Cómo estudiar este tema
1. `conceptos.md`.
2. `ejemplos/embeddings_juguete.py` (`python3 ejemplos/embeddings_juguete.py`).
3. `problemas.md`.

## Ver también
- [Tokens y tokenización](../tokens/README.md)
